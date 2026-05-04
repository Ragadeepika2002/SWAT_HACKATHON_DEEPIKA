import json
import random

# Realistic marketing variables
audiences = [
    "Enterprise decision makers", "Mid-market IT Directors", "Small business owners", 
    "Gen Z consumers", "Healthcare administrators", "Freelance developers", "E-commerce managers"
]

messages = [
    "Improve efficiency and reduce manual work", "Scale your infrastructure seamlessly",
    "Boost ROI with AI-driven insights", "Secure your data against modern threats",
    "Unlock creative potential with new tools", "Drive customer loyalty and retention"
]

timelines = [
    "Launch in 30 days", "Q3 Campaign (90 days)", "Holiday Blitz (14 days)", 
    "Always-on Evergreen", "Flash Sale (7 days)", "Q4 Push (60 days)"
]

metrics = [
    "Conversion rate", "Cost per Acquisition (CPA)", "Click-Through Rate (CTR)", 
    "Marketing Qualified Leads (MQLs)", "Return on Ad Spend (ROAS)", "Brand Awareness"
]

constraints_list = [
    "No competitor mentions", "Strict brand color guidelines", 
    "Must include compliance disclaimer", "Daily budget capped strictly", 
    "Requires legal approval before publishing", "None"
]

def enrich_dataset(file_path):
    print(f"Loading {file_path}...")
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
            
        print("Enriching data...")
        for campaign in data:
            # Randomly assign realistic values to the uniform columns
            campaign["target_audience"] = random.choice(audiences)
            campaign["key_message"] = random.choice(messages)
            campaign["timeline"] = random.choice(timelines)
            campaign["success_metrics"] = random.choice(metrics)
            campaign["constraints"] = random.choice(constraints_list)
            
            # Add some slight variation to the objective percentages too, just to be safe
            if "business_objective" in campaign and "Increase conversions by" in campaign["business_objective"]:
                campaign["business_objective"] = f"Increase conversions by {random.randint(10, 55)}%"

        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
            
        print("✅ Success! Your dataset is now highly realistic.")
        
    except Exception as e:
        print(f"🚨 Error: {e}")

if __name__ == "__main__":
    # Ensure this path points to your actual JSON file!
    enrich_dataset("data/dataset.json")