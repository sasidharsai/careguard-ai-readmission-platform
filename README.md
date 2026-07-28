# CareGuard AI — Hospital Readmission Risk & Care Management Intelligence Platform

An end-to-end healthcare analytics platform that predicts 30-day hospital readmission risk, forecasts patient volumes, and automates care management workflows using ML, generative AI, and enterprise workflow orchestration.

## Business Problem

Under CMS's Hospital Readmissions Reduction Program (HRRP), US hospitals face up to a 3% Medicare reimbursement penalty for excess 30-day readmissions — approximately $2-4M per year at risk for a mid-size hospital. This platform helps care management teams identify high-risk patients before discharge to prioritize interventions and reduce preventable readmissions.

## Key Features

- **Predictive Modeling**: LightGBM classifier (AUC 0.68) predicting 30-day readmission risk with SHAP explainability
- **Forecasting**: Prophet-based 12-week discharge volume forecasting for care management staffing
- **API Service**: Containerized FastAPI microservice with 4 REST endpoints
- **Executive Dashboard**: 4-page Power BI dashboard for clinical, operational, and model monitoring KPIs
- **Automated Workflows**: Two Power Automate workflows integrating Excel, SharePoint, Teams, Planner, Outlook, and Google Gemini AI

## Tech Stack

**Data & ML**: Python, Pandas, NumPy, Scikit-learn, LightGBM, XGBoost, SHAP, Prophet  
**API & Deployment**: FastAPI, Uvicorn, Docker, Pydantic  
**Visualization**: Power BI (DAX, Power Query)  
**Automation**: Microsoft Power Automate, SharePoint, Teams, Planner  
**Generative AI**: Google Gemini API  
**Dataset**: UCI Diabetes 130-US Hospitals (101,766 encounters, 130 hospitals, 50 features)

## Project Architecture

Raw Data (101K encounters)
↓
EDA + Feature Engineering (25+ engineered features)
↓
ML Model (LightGBM, AUC 0.68, SHAP explainability)
↓
FastAPI Service (Dockerized, 4 endpoints)
↓
Power Automate Workflows → Teams + Planner + Outlook
↓
Power BI Dashboard (4 pages) → Hospital Leadership

## Results

- **Model Performance**: LightGBM AUC 0.68 on 101K real hospital encounters
- **Top Predictors**: Prior inpatient visits, number of medications, length of stay, number of diagnoses
- **Forecast Accuracy**: Prophet delivers 12-week discharge volume forecasts
- **Business Impact**: Framework supports potential 15-20% reduction in preventable readmissions

## Repository Structure

careguard-ai-readmission-platform/
├── notebooks/ # Analysis and modeling notebooks
├── api/ # FastAPI service + Dockerfile
├── powerbi/ # Dashboard screenshots
├── automation/ # Power Automate documentation
├── docs/ # Additional documentation
└── README.md

## Screenshots

### Power BI Dashboard
![Executive Overview](Power%20bi/dashboard_page1_executive.png)
![Model Monitoring](Power%20bi/dashboard_page4_monitoring.png)

### Power Automate Workflows
![Workflow 1](Automation/powerautomate_flow1_diagram.png)
![Workflow 2](Automation/powerautomate_flow2_diagram.jpeg)

## Author

**Sasidhar Sai Arja**  
MS Information Systems, Central Michigan University (May 2026)  
[LinkedIn](https://linkedin.com/in/sasidharsaiarja) · [GitHub](https://github.com/sasidharsai) · sasidharsaiarja@gmail.com

## Note on Data

The Diabetes 130 dataset is publicly available from the UCI Machine Learning Repository. This project uses it for educational and portfolio demonstration purposes. No protected health information (PHI) is used.