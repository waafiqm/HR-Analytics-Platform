# HR Operations Analytics & Automation Platform

An end-to-end Business Intelligence, Data Engineering, and Process Automation solution built to optimize workforce visibility, track attrition metrics, and automate operational reporting.


![Power BI](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=flat&logo=powerbi&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Power Automate](https://img.shields.io/badge/Power_Automate-Desktop_RPA-0078D4?style=flat&logo=microsoftpowerautomate&logoColor=white)

---

## Project Overview
HR Operations teams often rely on manual Excel reporting, leading to fragmented metrics and high operational overhead. This platform bridges that gap by providing:
1. **Interactive Dashboards (Power BI & Streamlit):** Centralized executive metrics for attrition rate, compensation distributions, and employee satisfaction.
2. **Process Automation (Power Automate Desktop):** An RPA desktop flow that automatically processes onboarding request queues and distributes monthly dashboard PDF exports.
3. **Business Requirements & Documentation:** Complete Business Requirements Document (BRD) and Technical Handoff specifications.

---

## Repository Structure
```text
HR-Analytics-Platform/
├── data/                  # Raw and cleaned CSV datasets + clean_data.py script + Onboarding_Queue sheets
├── dashboard-powerbi/     # Power BI (.pbix) files and DAX measure documentation
├── dashboard-python/      # Streamlit interactive application (app.py)
├── docs/                  # Business Requirements Document (BRD), Power Automate RPA flow logic & step-by-step specifications, & Technical Handoff
├── requirements/          # Python environment dependencies (requirements.txt)
└── screenshots/           # Application visuals and workflow execution screenshots
```

## Key Features & Screenshots
1. Interactive Python Dashboard (Streamlit & Plotly)
    - Filter workforce metrics dynamically by Department, Gender, and OverTime Status.
    - Real-time calculation of Attrition Rate, Average Salary, and Job Satisfaction metrics.
![Streamlit Dashboard](screenshots/streamlit_app.png)

2. Executive Power BI Dashboard
    - Comprehensive visual reporting with standardized DAX measures.
![Power BI Dashboard](screenshots/HR_Analytics_Dashboard.png)

3. Power Automate Desktop RPA Flow
    - Automated decision-prompting loop for Onboarding_Queue.xlsx processing.
    - Built-in exit-loop logic for blank rows to optimize processing time.
![Monthly HR Report Export Flow](screenshots/Monthly_HR_Report_Export_Flow.png)
![Onboarding Approval Flow](screenshots/Onboarding_Approval_Flow.png)

## How to Run Locally
Prerequisites
- Python 3.10+
- Power BI Desktop
- Power Automate Desktop if copying workflows from screenshots

Setup Steps
1. Clone the repository:
```
git clone https://github.com/waafiqm/HR-Analytics-Platform.git
cd HR-Analytics-Platform
```
2. Clean the raw dataset if needed:
```
python data/clean_data.py
```
3. Launch the Streamlit web app:
```
pip install -r requirements/requirements.txt
python -m streamlit run dashboard-python/app.py
```