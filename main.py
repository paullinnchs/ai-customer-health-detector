import csv
import json
import os
import re
import requests
from dotenv import load_dotenv
import anthropic

# Load environment variables
load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
slack_webhook_url = os.getenv("SLACK_WEBHOOK_URL")

print("API KEY LOADED:", api_key is not None)
print("SLACK WEBHOOK LOADED:", slack_webhook_url is not None)

client = anthropic.Anthropic(api_key=api_key)


# Clean Claude response (removes markdown if present)
def clean_json_text(text):
    text = text.strip()
    text = re.sub(r"^```json\s*", "", text)
    text = re.sub(r"^```\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


# Call Claude to analyze account
def analyze_account(row):
    prompt = f"""
You are a Customer Success expert analyzing customer health and churn risk.

Return ONLY valid raw JSON.
No markdown. No explanation.

Use this structure:
{{
  "summary": "short account health summary",
  "health_score": 0,
  "risk_level": "Low or Medium or High",
  "next_step": "recommended action"
}}

Account Data:
Account Name: {row["account_name"]}
ARR: {row["arr"]}
Last Activity Days: {row["last_activity_days"]}
Open Tickets: {row["open_tickets"]}
NPS Score: {row["nps_score"]}
Renewal Date: {row["renewal_date"]}
"""

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}],
    )

    raw_text = response.content[0].text
    print("\nRAW CLAUDE RESPONSE:\n", raw_text)

    cleaned = clean_json_text(raw_text)
    return json.loads(cleaned)


# Send message to Slack
def send_slack(message):
    if not slack_webhook_url:
        print("No Slack webhook found.")
        return

    response = requests.post(slack_webhook_url, json={"text": message})

    if response.status_code == 200:
        print("Slack alert sent.")
    else:
        print("Slack error:", response.status_code, response.text)


# Main workflow
def main():
    with open("accounts.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            result = analyze_account(row)

            print("\nAccount:", row["account_name"])
            print("Risk Level:", result["risk_level"])

            # Only send alerts for HIGH risk
            if result["risk_level"] == "High":
                message = f"""
🚨 *At-Risk Account Detected*

*Account:* {row['account_name']}
*ARR:* ${row['arr']}

━━━━━━━━━━

*📊 Health Score:* {result['health_score']}
*⚠️ Risk Level:* {result['risk_level']}

*🧠 Summary*
{result['summary']}

*👉 Recommended Action*
{result['next_step']}

━━━━━━━━━━
"""
                send_slack(message)


if __name__ == "__main__":
    main()