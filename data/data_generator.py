import random
import json
from faker import Faker

fake = Faker()

channels = ["Email", "LinkedIn", "Google Ads", "Instagram"]


def generate():
    return {
        "campaign_name": fake.company(),
        "business_objective": f"Increase conversions by {random.randint(10, 50)}%",
        "target_audience": "Enterprise decision makers",
        "key_message": "Improve efficiency and reduce manual work",
        "channels": random.sample(channels, 3),
        "budget": random.choice([None, random.randint(5000, 20000)]),
        "timeline": "Launch in 30 days",
        "success_metrics": "Conversion rate",
        "constraints": "No competitor mentions"
    }


data = [generate() for _ in range(50)]

with open("dataset.json", "w") as f:
    json.dump(data, f, indent=2)

print("Dataset generated")