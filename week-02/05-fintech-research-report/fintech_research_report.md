# How Paytm Uses Data Analytics: FinTech Research Report

*Platform studied: Paytm (One97 Communications), an Indian payments and financial services company. Prepared 23 Nov 2026 for the Bluestock Fintech Data Analyst Internship, Week 2.*

## Summary

Paytm uses its transaction data to make four kinds of decisions: which payments and accounts are fraudulent, which merchants to serve, retain or offer loans to, which users to target with which offer, and where to cut cost. The evidence is strongest on scale (8 crore monthly transacting users, 1.57 crore merchant subscriptions) and weakest on impact: almost every outcome figure is company-reported, and Paytm does not say how much of its profit comes from analytics.

## Platform snapshot (Q1 FY27, quarter to 30 June 2026)

| Metric | Value |
|---|---|
| Monthly transacting users | 8 crore (+60 lakh year on year) |
| Merchant GMV | ₹7.1 lakh crore (+31%) |
| Consumer UPI transaction value | ₹5.9 lakh crore (+45%) |
| Merchant subscriptions (devices) | 1.57 crore (+27 lakh) |
| Financial services revenue | ₹814 crore (+45%) |
| Revenue from operations | ₹2,448 crore (+28%) |
| Net profit | ₹220 crore (+79%) |

All figures as reported by Paytm for Q1 FY27.

## Where data analytics is used

| Area | Data used | Decision or customer benefit | Evidence and caveat |
|---|---|---|---|
| Fraud and risk | Transaction patterns, device and user behaviour | Real-time flagging of suspicious payments and account takeover; protects users and cuts losses | Paytm's Pi platform and its PLM model (embeddings of users, merchants and devices). Paytm reports a 92% success rate against instrument takeover fraud in early results, with no baseline given. |
| Lending | Payment history, merchant sales patterns | Which merchants and users to offer loans to; risk insights for lending partners | Over half of merchant loan disbursements came from repeat borrowers in Q1 FY27 (company-reported). |
| Collections | Repayment behaviour | Prioritising and timing collection effort | Paytm credits its AI fraud and collections engine as a contributor to the FY26 profit turnaround; the contribution is not quantified. |
| Merchant lifecycle | Onboarding data, device activity, sales | Faster onboarding, retention actions, pricing optimisation, insights shown on the Soundbox | Paytm ARMS platform; AI Soundbox on 1.57 crore storefronts; Paytm says these improved merchant retention and lifetime value. |
| Personalisation and acquisition | App usage, demographics, behaviour | Choosing higher-quality new users and tailoring offers | PLM supports smart campaigning; no figures disclosed. |
| Internal operations | Engineering and platform cost data | Faster software delivery, lower cost | Platform-building cost fell 3% to ₹729 crore; software, cloud and data-centre cost fell 5% to ₹159 crore in Q1 FY27. |

## Customer experience

Merchants see the benefit as a Soundbox that confirms payments and also gives business information and help. Consumers see it indirectly: payment fraud screening, loan and product offers matched to their behaviour, and in a travel-ticketing test, an agent-style interface. Paytm's CEO said conversion on that interface is seven to eight times a standard one; this is a claim from an earnings call with no baseline or time period.

## Business decisions

Analytics shapes where Paytm spends and what it sells. Financial services distribution, mostly loans offered through partners, is now about 31% of revenue, and its growth depends on picking the right merchants to offer credit to and collecting reliably. Merchant retention and device deployment (27 lakh net new devices in a year) are guided by lifecycle data. Cost lines such as cloud and platform spend are being managed down while revenue grows 28%.

## How the data flows

A customer taps to pay in the app. The backend authorises the payment and writes it to a transactions database. The same event goes to a log stream and a data pipeline, then to a warehouse where fraud, lending and merchant models are trained, and finally to dashboards that analysts and business teams use. The accompanying architecture diagram shows this path.

## Critical view

Three limits on the evidence. First, outcome numbers come from Paytm's own earnings material and blog; none are independently audited. Second, "92% success" is an early result with no stated baseline, sample or time period. Third, linking analytics to the profit turnaround is a statement, not a measurement. A fourth risk is structural: much of this runs on regulated activities such as payment aggregation and lending distribution, so permissions and data protection rules affect what Paytm can do with the data. The online payment aggregator licence Paytm received last year is already credited with helping online merchant growth.

## What a data analyst would do here

Build merchant retention cohorts by device type and onboarding month. Measure fraud alerts by precision and false-positive rate, since blocking a good payment also costs revenue. Track repeat-borrower share and collection efficiency by lending partner. Compare Paytm's UPI growth against industry growth over time. Each answers a decision in the table above with data a company like Bluestock's own clients would hold.

## Sources

- Paytm, Q1 FY27 results and datapack: paytm.com/blog/investor-relations (22 Jul 2026)
- Paytm blog, "Why Paytm Is Building Applied AI, Not Just Another Chatbot" (12 Aug 2026)
- Paytm Pi, "Introducing PLM": pi.paytm.com
- Outlook Business, "Paytm Turned Profitable and Now It Is Going All In on AI" (8 May 2026)
- Inc42, "Paytm Dreams The AI Dream" and "Payments vs Lending: The Tale of Paytm's Two Engines"
- Free Press Journal, Open Magazine, Upstox: Q1 FY27 coverage
