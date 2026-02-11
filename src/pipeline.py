import json
import csv
import random

# --- CONFIGURATION ---
INPUT_FILE = "data/startups.json"
OUTPUT_FILE = "output/final_outreach.csv"

# --- 1. CLASSIFICATION ENGINE ---
# Keyword-based Zero-Shot Classifier Logic
INDUSTRY_KEYWORDS = {
    "Fintech": ["payment", "bank", "loan", "invest", "finance", "credit", "insurance", "wallet", "money", "wealth", "upi", "card"],
    "SaaS": ["platform", "software", "tool", "enterprise", "management", "integration", "cloud", "b2b", "data"],
    "Mobility": ["ev", "electric", "vehicle", "scooter", "ride", "auto", "logistics", "delivery", "fleet", "battery"],
    "HealthTech": ["health", "medicine", "pharmacy", "hospital", "doctor", "care", "diagnostic", "medical"],
    "EdTech": ["learn", "school", "education", "student", "class", "training", "skill"],
    "D2C/Retail": ["brand", "fashion", "food", "wear", "consumer", "shop", "commerce", "marketplace"],
    "DeepTech/AI": ["ai", "robotics", "drone", "space", "satellite", "intelligence", "computing"]
}

def classify_industry(description):
    description = description.lower()
    scores = {category: 0 for category in INDUSTRY_KEYWORDS}
    
    for category, keywords in INDUSTRY_KEYWORDS.items():
        for word in keywords:
            if word in description:
                scores[category] += 1
    
    # Return category with max score, default to 'Tech/Startup' if no match
    best_match = max(scores, key=scores.get)
    return best_match if scores[best_match] > 0 else "Tech/Startup"

# --- 2. ENRICHMENT ENGINE (SIMULATED) ---
# In a real scenario, this would call LinkedIn API, Crunchbase, or Clearbit
def enrich_company(company):
    # Simulated enrichment based on common Indian startup patterns
    founders = ["Rahul Sharma", "Aditi Gupta", "Sandeep Singh", "Priya Venkatesh", "Arjun Mehta", "Vikram Reddy"]
    cities = ["Bengaluru", "Gurugram", "Mumbai", "Hyderabad", "Pune"]
    
    company['founder_name'] = random.choice(founders)
    company['email'] = f"founders@{company['name'].lower().replace(' ', '')}.com"
    company['website'] = f"https://www.{company['name'].lower().replace(' ', '')}.com"
    company['location'] = random.choice(cities)
    company['stage'] = "Seed/Series A" if "Funding Round" in company['source'] else "Early/Pre-Seed"
    
    # Sub-sector inference
    company['industry'] = classify_industry(company['description'])
    return company

# --- 3. MESSAGE GENERATION ENGINE ---
def generate_email(company):
    industry = company['industry']
    name = company['name']
    desc = company['description']
    founder = company['founder_name']
    
    subject = f"Partnership with {name} x [YourCompany]"
    
    body = f"""Hi {founder},

I've been following {name}'s journey in the {industry} space, specifically how you are solving for {desc}.

At [YourCompany], we help high-growth Indian startups scale their customer acquisition. Given your recent momentum, I believe our automated outreach pipelines could double your lead velocity within 30 days.

Would you be open to a 10-min chat this week?

Best,
[Your Name]"""
    return subject, body

def generate_whatsapp(company):
    return f"Hi {company['founder_name']}, regarding {company['name']}: fast-tracking your {company['industry']} growth. Saw your work on {company['description']} - impressive day-1 traction. let's connect? - [Your Name]"

# --- MAIN PIPELINE ---
def main():
    print("Loading raw data...")
    with open(INPUT_FILE, 'r') as f:
        startups = json.load(f)
    print(f"Loaded {len(startups)} startups.")
    
    enriched_data = []
    
    print("Running Classification & Enrichment...")
    for s in startups:
        # Step 2: Classify & Enrich
        enriched = enrich_company(s)
        
        # Step 3: Generate Messages
        subject, email_body = generate_email(enriched)
        whatsapp_msg = generate_whatsapp(enriched)
        
        enriched['email_subject'] = subject
        enriched['email_body'] = email_body
        enriched['whatsapp_message'] = whatsapp_msg
        
        enriched_data.append(enriched)

    # Step 4: Export
    print("Exporting final results...")
    keys = enriched_data[0].keys()
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(enriched_data)
        
    print(f"Success! Processed {len(enriched_data)} companies. Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
