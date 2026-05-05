# AI Customer Health Detector

Claude-powered customer health workflow that analyzes account data, detects churn risk, and sends Slack alerts for high-risk customers.

---

## 🚀 Overview

This project simulates a Customer Success workflow that:

- Reads account data from a CSV file
- Uses Claude AI to analyze account health
- Returns structured insights (health score, risk level, summary)
- Flags high-risk accounts
- Sends real-time alerts to Slack

---

## 🧠 Workflow

CSV → Claude API → JSON Output → Risk Filter → Slack Alert

---

## 📊 Example Output

🚨 **At-Risk Account Detected**

**Account:** DriftNet  
**ARR:** $120,000  

**Health Score:** 28  
**Risk Level:** High  

**Summary:**  
High-value account showing strong churn signals (low NPS, inactivity, unresolved tickets).

**Next Step:**  
Immediate outreach required. Schedule executive-level call.

---

## 🛠 Tech Stack

- Python
- Claude API (Anthropic)
- Slack Webhooks
- CSV
- python-dotenv
- requests

---

## 💼 Business Value

- Detect churn risk early  
- Prioritize high-risk accounts  
- Improve retention workflows  
- Reduce manual analysis  

---

## 🔮 Future Improvements

- Airtable / CRM integration  
- Scheduled monitoring  
- Dashboard UI  
- Multi-channel alerts  

---

## ⚠️ Setup Notes

This repo uses environment variables:
