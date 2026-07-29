# 🏥 CareGuard AI — Hospital Readmission Risk & Care Management Intelligence Platform

## 📌 Project Overview

This project presents an end-to-end healthcare analytics platform designed to predict 30-day hospital readmission risk, forecast patient discharge volumes, and automate care management workflows. Using Python, machine learning, generative AI, FastAPI, Docker, Microsoft Power Automate, and Power BI, the platform transforms 101,766 real hospital encounters into predictive insights, deployable APIs, and automated executive reporting.

The project covers the complete data science and ML engineering lifecycle, including exploratory data analysis, feature engineering, machine learning modeling, time-series forecasting, API deployment, workflow automation, and executive dashboard development.

---

## 🎯 Business Objectives

- Predict which patients are at high risk of 30-day hospital readmission before discharge.
- Support hospitals in avoiding CMS Hospital Readmissions Reduction Program (HRRP) penalties of up to 3% Medicare reimbursement (~$2-4M per hospital annually).
- Forecast weekly patient discharge volumes for care management staffing decisions.
- Deploy the trained ML model as a production-ready containerized API.
- Automate high-risk patient alerts and executive reporting workflows.
- Deliver an interactive dashboard for clinical, operational, and model-monitoring KPIs.

---

## 📊 Dataset Summary

| Metric | Value |
|----------|----------|
| Total Encounters | 101,766 |
| Unique Patients | 71,518 |
| Features | 50 |
| Hospitals | 130 |
| Time Period | 1999–2008 |
| 30-Day Readmission Rate | 11.16% |
| Data Source | UCI ML Repository (Diabetes 130-US Hospitals) |

---

## 🛠️ Tools & Technologies

- **Programming:** Python, SQL,SQlite
- **Data Science:** Pandas, NumPy, Scikit-learn, LightGBM, XGBoost, SHAP
- **Forecasting:** Prophet
- **API & Deployment:** FastAPI, Uvicorn, Docker,
- **Visualization:** Power BI (DAX, Power Query), Matplotlib, Seaborn
- **Automation:** Microsoft Power Automate, SharePoint, Teams, Planner, Outlook
- **Generative AI:** Google Gemini API
- **Version Control:** Git & GitHub
- **Development:** Jupyter Notebook, VS Code

---

## 📂 Project Workflow

### 1. Data Preparation & EDA
- Loaded 101,766 hospital encounters from UCI Diabetes 130 dataset.
- Handled missing values coded as '?' across 50 features.
- Dropped columns with over 90% missingness (weight, max_glu_serum).
- Filled categorical missing values with meaningful labels.
- Created binary target variable (`readmitted_30d`).
- Analyzed readmission patterns across age, gender, race, admission type, discharge disposition, prior utilization, length of stay, medications, and diagnoses.

---

### 2. Feature Engineering
Engineered 25+ predictive features across five categories:

#### Utilization History
- Total prior visits (outpatient + emergency + inpatient)
- Prior inpatient flag
- Prior emergency flag
- High prior utilizer flag

#### Current Hospitalization
- Long stay indicator
- High medication count flag
- Many diagnoses flag
- Medication changed indicator

#### Care Complexity
- Polypharmacy indicator
- High-risk discharge destination flag
- Emergency admission flag
- Elderly patient flag
- A1C tested indicator

#### Diagnosis-Based
- Diabetes flag
- ICD-9 diagnosis grouping

#### Encoded Categorical Features
- Race, gender, age brackets, admission type, diagnosis group, A1C result, and medication changes

---

### 3. Machine Learning Modeling
- Applied stratified 80/20 train-test split (81,436 training, 20,359 test rows).
- Trained baseline Logistic Regression with class weight balancing.
- Trained LightGBM classifier with 200 estimators, learning rate 0.05, max depth 7.
- Handled class imbalance (11.16% positive class) with balanced class weights.
- Applied SHAP-based explainability to identify top risk drivers.
- Saved trained model and feature list as joblib artifacts.

---

### 4. Time-Series Forecasting
- Aggregated encounters into weekly discharge volume time series.
- Built Prophet forecasting model with weekly and yearly seasonality.
- Forecasted 12 weeks ahead for care management capacity planning.

---

### 5. API Deployment (FastAPI + Docker)
- Built FastAPI service with four REST endpoints (`/`, `/health`, `/model-info`, `/predict`).
- Applied Pydantic schemas for input validation.
- Containerized the service using Docker with libgomp1 support for LightGBM.
- Deployed and tested locally, serving predictions in ~50ms.

---

### 6. Automation (Microsoft Power Automate + Gemini AI)

**Workflow 1: Weekly Executive Report (Scheduled)**
- Reads real patient data from OneDrive Excel file.
- Calculates KPIs using Filter array logic (total patients, high-risk count, at-risk percentage).
- Calls Google Gemini API to generate an executive narrative summary.
- Emails the report to hospital leadership via Outlook.

**Workflow 2: High-Risk Patient Alert (Event-Driven)**
- Triggered when new patients are added to SharePoint list.
- Filters for Very High risk tier.
- Calls Gemini API to generate personalized care coordinator briefing.
- Sends Microsoft Teams adaptive card notification.
- Creates Microsoft Planner task for care team follow-up.

---

### 7. Power BI Dashboard
Designed a 4-page executive dashboard covering:
- **Executive Overview** — total encounters, readmission rate, LOS, high-risk patients, readmission trends by age, diagnosis, and admission type.
- **Patient Risk Analysis** — readmission drivers by admission type, discharge destination, length of stay, and comorbidity.
- **Care Manager Worklist** — filterable patient list with risk scores and slicers for prioritized outreach.
- **Model Monitoring** — model AUC, training/test set sizes, feature importance, and positive class rate.

---

---
### 8. SQL Analysis
Ten analytical SQL queries covering key hospital business questions:

- Overall readmission metrics and rates
- Readmission patterns by age group
- Discharge destination risk analysis
- Prior hospital utilization impact
- Length of stay correlation
- Top diagnoses by volume and readmission rate
- Multi-dimensional analysis (age × admission type)
- Diagnosis groups ranked by risk using window functions
- High-risk patient cohort identification using CTEs
- Executive summary combining key metrics via UNION

SQL techniques demonstrated: aggregations, GROUP BY, HAVING, WHERE, ORDER BY, CASE statements, subqueries, CTEs (WITH clause), window functions (RANK OVER), and UNION ALL.

---

## 🔍 Key Insights

### Patient Population
- 11.16% of hospital encounters resulted in 30-day readmission.
- Patients with 3+ prior inpatient visits show 2-3x higher readmission rates.
- Elderly patients (65+) represent the largest at-risk segment.

### Clinical Drivers
- Top predictors of readmission: prior inpatient visits, number of medications, length of stay, number of diagnoses, and number of lab procedures.
- Circulatory, respiratory, and diabetes-related diagnoses correlate with higher readmission risk.
- Patients discharged to Skilled Nursing Facilities (SNF) show elevated readmission rates.

### Operational Impact
- Care managers can prioritize the top 10% risk-tier patients to prevent most readmissions.
- Weekly discharge forecasting supports proactive staffing decisions.

---

## 📈 Model Performance

| Model | AUC | Notes |
|----------|----------|----------|
| Logistic Regression (Baseline) | 0.63 | With class weight balancing |
| LightGBM (Final Model) | 0.68 | With SHAP explainability |

### Business Impact
- Framework supports potential 15-20% reduction in preventable readmissions.
- Protects approximately $2-4M per hospital in Medicare HRRP penalties annually.

---

## 📊 Power BI Dashboard

### Dashboard Preview

**Executive Overview**
![Executive Overview](Power%20bi/dashboard_page1_executive.png)

**Patient Risk Analysis**
![Patient Risk Analysis](Power%20bi/dashboard_page2_risk_analysis.png)

**Care Manager Worklist**
![Care Manager Worklist](Power%20bi/dashboard_page3_worklist.png)

**Model Monitoring**
![Model Monitoring](Power%20bi/dashboard_page4_monitoring.png)

---

## ⚙️ Power Automate Workflows

### Workflow 1: Weekly Executive Report
![Workflow 1 Diagram](Automation/powerautomate_flow1_diagram.png)
![Workflow 1 Email Output](Automation/powerautomate_flow1_email.png)

### Workflow 2: High-Risk Patient Alert
![Workflow 2 Diagram](Automation/powerautomate_flow2_diagram.jpeg)
![Workflow 2 Teams Alert](Automation/powerautomate_flow2_teams.jpeg)
![Workflow 2 Planner Task](Automation/powerautomate_flow2_planner.jpeg)

---

## 📁 Repository Structure

```text
careguard-ai-readmission-platform/
│
├── 01_eda.ipynb
├── 02_feature engineering.ipynb
├── 03_modeling.ipynb
├── 04_forecasting.ipynb
├── 05_powerautomate_data_prep.ipynb
├── 06_sql_analysis.ipynb
│
├── API/
│   ├── main.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── Automation/
│   ├── powerautomate_flow1_diagram.png
│   ├── powerautomate_flow1_email.png
│   ├── powerautomate_flow2_diagram.jpeg
│   ├── powerautomate_flow2_teams.jpeg
│   └── powerautomate_flow2_planner.jpeg
│
├── Power bi/
│   ├── dashboard_page1_executive.png
│   ├── dashboard_page2_risk_analysis.png
│   ├── dashboard_page3_worklist.png
│   ├── dashboard_page4_monitoring.png
│   └── healthcare_dashboard.pbix
│
├── .gitignore
└── README.md
```

---

## 🚀 Outcomes

This project demonstrates practical experience in:

- Machine Learning Model Development
- Feature Engineering
- Model Explainability (SHAP)
- Time-Series Forecasting
- API Development (FastAPI)
- Containerization (Docker)
- Workflow Automation (Microsoft Power Automate)
- Generative AI Integration (Google Gemini API)
- Business Intelligence (Power BI)
- Data Storytelling
- Version Control (Git & GitHub)

The platform delivers a comprehensive, production-oriented solution for healthcare organizations to predict readmission risk, forecast patient volumes, and automate care management workflows — supporting data-driven decisions that can reduce preventable readmissions and protect Medicare reimbursement under HRRP.

---

## 👤 Author

**Sasidhar Sai Arja**
MS Information Systems, Central Michigan University (May 2026)

[LinkedIn](https://linkedin.com/in/sasidharsaiarja) · [GitHub](https://github.com/sasidharsai) · sasidharsaiarja@gmail.com