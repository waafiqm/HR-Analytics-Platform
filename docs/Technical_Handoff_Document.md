# Technical Handoff & Architecture Document
**Project Name:** HR Operations Analytics & Automation Platform  
**Author:** Business Analyst / Data Operations  
**Date:** July 2026  
**Status:** Production Ready  

---

## 1. System Architecture Overview
The HR Operations Analytics Platform is a hybrid analytics and workflow automation suite designed to process raw workforce data, model key performance indicators (KPIs), deliver interactive visual analytics, and automate recurring reporting tasks.

+--------------------------+
|  Raw IBM HR Dataset      |
|  (WA_Fn-UseC_-HR...)     |
+------------+-------------+
|
v
+--------------------------+
|  Python Data Cleaning    |  --> Outputs: cleaned_hr_data.csv
|  (data/clean_data.py)    |
+------------+-------------+
|
+------+------+
|             |
v             v
+-----------+ +-----------+
| Power BI  | | Streamlit |
| Dashboard | | Web App   |
+-----------+ +-----------+
|
v
+-------------------------------------+
|  Power Automate Desktop Flow        |
|  (RPA Batch Refresh & Email Export) |
+-------------------------------------+

---

## 2. Data Pipeline & Transformations
* **Raw Ingestion:** Ingests `WA_Fn-UseC_-HR-Employee-Attrition.csv` (1,470 records).
* **Column Elimination:** Drops non-informative constant columns (`EmployeeCount`, `StandardHours`, `Over18`).
* **Feature Engineering:**
  * `Attrition_Flag`: Converts string values (`Yes`/`No`) into binary numeric values (`1`/`0`).
  * `Age Group`: Segments employee ages into standardized brackets (`<25`, `25-34`, `35-44`, `45-54`, `55+`).
  * `Tenure Group`: Categorizes employee tenure (`<1 Year`, `1-3 Years`, `4-5 Years`, `6-10 Years`, `10+ Years`).

---

## 3. Data Model & DAX Measures

### Data Schema
* **Primary Table:** `cleaned_hr_data`
* **Measure Grouping:** `_Measures` table

### Core DAX Measures
```dax
Total Headcount = COUNTROWS(cleaned_hr_data)

Attrition Count = SUM(cleaned_hr_data[Attrition_Flag])

Attrition Rate = DIVIDE([Attrition Count], [Total Headcount], 0)

Avg Monthly Salary = AVERAGE(cleaned_hr_data[MonthlyIncome])

Avg Tenure Years = AVERAGE(cleaned_hr_data[YearsAtCompany])
```

## 4. Automation & RPA Specifications
Local RPA Flow: Onboarding_Approval_Flow
- Trigger: Iterates over Onboarding_Queue.xlsx.
- Logic: Evaluates rows where Status == 'Pending Approval'.
- Action: Displays UI approval prompt, updates cell value (Approved/Rejected), and exits loop upon encountering empty rows.

Local RPA Flow: Local_HR_Report_Export
- Trigger: On-demand or scheduled execution.
- Actions: Launches Power BI Desktop, executes keyboard shortcuts (Ctrl+Alt+F5), exports PDF output, and emails report to stakeholders via Outlook.

## 5. Deployment & Maintenance Instructions
1. Python Dependencies: Run pip install -r requirements/requirements.txt.
2. Launch Streamlit App: Execute streamlit run dashboard-python/app.py.
3. Power BI Update Procedure: Replace data/cleaned_hr_data.csv with updated month-end data, open dashboard-powerbi/HR_Operations_Dashboard.pbix, and click Refresh.
