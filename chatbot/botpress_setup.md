# Botpress Chatbot Setup Guide

## Overview

This project integrates a **Botpress** AI chatbot as a real estate assistant
embedded directly inside the Streamlit dashboard.

---

## Step 1 — Create a Botpress Account

1. Go to [https://botpress.com](https://botpress.com)
2. Click **Get Started for Free**
3. Sign up with your email or Google account

---

## Step 2 — Create a New Bot

1. In your Botpress dashboard, click **+ Create Bot**
2. Name it: `Gujarat Estates AI Assistant`
3. Select the **Agent** template (or start blank)

---

## Step 3 — Configure the Bot Knowledge Base

Go to **Knowledge Bases** and add the following info so the bot can answer questions:

```
Gujarat Real Estate Market Data:

- Cities: Ahmedabad, Surat, Vadodara, Rajkot, Gandhinagar, Bhavnagar, Jamnagar
- Most expensive city: Ahmedabad (~₹5,200/sq.ft)
- Most affordable city: Bhavnagar (~₹3,200/sq.ft)
- Property types: Apartment, Villa, Row House
- Locality tiers: Prime, Mid, Developing
- Prime tier: 40-60% more expensive than Developing
- Furnished properties: Add ₹8-15 Lakhs over unfurnished
- Parking: Adds ~₹3 Lakhs to property value
- Metro proximity: Every 1 km closer adds ~₹2-4 Lakhs
- Average market price: ₹50 Lakh - ₹2 Crore range
- Price categories: Affordable (<₹50L), Mid Range (₹50L-₹1.5Cr), Premium (>₹1.5Cr)
```

---

## Step 4 — Sample Bot Q&A to Configure

| Question | Answer |
|----------|--------|
| What is the average property price in Ahmedabad? | Ahmedabad has the highest average price in Gujarat, approximately ₹60–80 Lakh for apartments and ₹1.5–3 Crore for Villas in Prime areas like Satellite and Prahlad Nagar. |
| Which city is cheapest in Gujarat? | Bhavnagar is the most affordable city with an average ₹/sq.ft of around ₹3,200. Great for first-time buyers. |
| How does area affect property price? | Larger area = higher price, but location has a stronger influence. A 1,200 sq.ft apartment in Ahmedabad (Prime) can cost more than a 2,000 sq.ft property in Bhavnagar (Developing). |
| Explain the price estimator. | Navigate to '💰 AI Price Estimator' in the sidebar. Enter city, locality, area, property type, furnishing, tier, parking, metro distance, and property age. Click 'Estimate' to get an AI prediction with ±7% confidence range. |
| Which areas are prime locations in Surat? | Vesu, Adajan, and Piplod are top Prime localities in Surat — popular with NRIs and professionals. |
| What is a locality tier? | Localities are classified as Prime (best infrastructure), Mid (good value), or Developing (newer areas with growth potential). Prime areas cost 40-60% more than Developing ones. |

---

## Step 5 — Get Your Bot Credentials

1. In Botpress, go to **Integrations → Webchat**
2. Enable the Webchat integration
3. Copy:
   - **Bot ID** (e.g., `abc123xyz`)
   - **Client ID** (shown in the Webchat config)

---

## Step 6 — Update the Dashboard Code

Open `dashboard/app.py` and find these two lines in the **Chatbot Assistant** section:

```python
"botId": "YOUR_BOT_ID_HERE",
"clientId": "YOUR_CLIENT_ID_HERE",
```

Replace them with your actual credentials:

```python
"botId": "abc123xyz",
"clientId": "def456uvw",
```

---

## Step 7 — Test in the Dashboard

1. Run the Streamlit app:
   ```bash
   streamlit run dashboard/app.py
   ```
2. Navigate to **💬 Chatbot Assistant** in the sidebar
3. The live Botpress webchat widget should appear and open automatically

---

## Notes

- Botpress free tier supports up to **5,000 messages/month** — sufficient for demos
- The fallback UI (shown without credentials) demonstrates the chatbot layout
- You can also train the bot with your own `gujarat_housing_data.csv` data by uploading it as a knowledge file in Botpress
