# Sukh_aur_Samridhi_app
# CloudCredit: Cloud-Native Banking & Risk Engine 🏦

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![AWS](https://img.shields.io/badge/Cloud-AWS%20Serverless-orange)
![Status](https://img.shields.io/badge/Status-Prototype-green)

**CloudCredit** is a full-stack fintech prototype simulating the end-to-end lifecycle of a digital lending product. It integrates **Customer Onboarding**, **Real-Time Fraud Detection**, **Credit Underwriting**, and **Portfolio Risk Analytics** into a unified platform.



---

## 📖 Project Overview

The objective of this project was to architect a "Neo-Bank" solution that moves beyond simple CRUD operations to handle complex financial workflows. It demonstrates how modern banks use **Event-Driven Architecture** to balance user experience (speed) with risk management (security).

### Key Capabilities:
1.  **Digital Origination:** Seamless loan application interface for customers.
2.  **Algorithmic Underwriting:** Rule-based engines (Debt-to-Income, Credit Score) for instant decisions.
3.  **The "Fraud Shield":** Real-time anomaly detection using ML concepts to block high-risk transactions before settlement.
4.  **Risk Control Tower:** An interactive dashboard for Risk Officers to monitor portfolio health and approval rates.

---

## 🏗️ Architecture

The system follows a **Microservices** pattern, designed to be deployed on **AWS Serverless** infrastructure (Lambda/API Gateway) or run locally for demonstration.

```mermaid
graph LR
    User(Customer) -->|Apply| Frontend[Streamlit App]
    Frontend -->|JSON Payload| API[API Gateway / Controller]
    
    subgraph Decision Engine
    API -->|1. Velocity Check| Redis[(Cache)]
    API -->|2. Fraud Model| ML[Scikit-Learn Model]
    API -->|3. Credit Rules| Rules[Policy Engine]
    end
    
    Rules -->|Approved| DB[(PostgreSQL / Ledger)]
    Rules -->|Declined| Logs[(Audit Logs)]
    
    Analyst(Risk Officer) -->|Monitor| Frontend