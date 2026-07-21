Document Title: Business Requirements Document (BRD)
Project Name: HR Operations Analytics Platform
Author: Business Analyst (HR Operations)
Status: Draft / Approved
Version: 1.0

# 1. Executive Summary
The HR Leadership team currently lacks centralized, interactive visibility into workforce dynamics, attrition drivers, compensation distribution, and recruiting pipeline metrics. Manual reporting processes rely on static spreadsheets, causing delays, risk of human error, and inconsistent metric calculations.

This project delivers an end-to-end HR Operations Analytics Platform featuring interactive dashboards (Power BI and Python/Streamlit) and an automated reporting workflow (Power Automate) to reduce manual reporting effort by 80% and enable data-driven talent retention strategies.

# 2. Business Problem & Vision
## Problem Statement
- Data Fragmentation: Workforce data resides in disconnected flat files, hindering real-time decision-making.
- High Manual Effort: Preparing monthly attrition and headcount reports requires 10+ hours of manual Excel aggregation per month.
- Proactive Retention Deficit: HR partners lack actionable visibility into key attrition indicators (e.g., overtime, commute distance, salary ratios).

## Project Vision
To empower HR Business Partners (HRBPs) and executives with self-service analytics and automated notifications, enabling proactive workforce strategy and operational efficiency.

# 3. Stakeholders & User Roles
| Stakeholder / Role | Primary Needs | Key Outputs / Interface |
| :---     | :---    | :---     |
| Chief Human Resources Officer (CHRO)     | High-level workforce health KPIs, quarterly attrition trends, executive summaries   | Power BI Executive Overview    |
| HR Business Partners (HRBPs)  | Granular department-level filtering, employee satisfaction metrics, overtime risk flags     | Power BI & Streamlit Interactive Dashboards     |
| Talent Acquisition / Ops Team | Time-to-hire tracking, offer acceptance rates, pipeline bottleneck identification     | Recruiting Analytics Page     |
| Business Analyst (Maintainer) | Data pipeline stability, documented business logic, automated report delivery     | Technical Handoff & Power Automate Flows     |

# 4. Scope of the Solution
| IN SCOPE |
| :---:     |
Ingestion & sanitization of IBM HR Attrition & Recruiting datasets 
  Multi-page Power BI Dashboard (Executive, Attrition, Compensation)  
  Self-service Python/Streamlit web app with interactive filters       
  Power Automate workflow for automated report delivery               
 Standardized DAX metric calculations (Attrition Rate, Tenure) |

| OUT OF SCOPE |
| :---:     |
Direct live API integration with enterprise HRIS (e.g., Workday) 
  Predictive machine learning models for employee flight risk          
 Write-back capabilities to modify employee core records |

# 5. Functional Requirements (FR)
Requirements are categorized using functional IDs:
- **FR-01 (KPI Summaries)**: The system shall display top-level metrics on every page: Total Employees, Attrition Count, Attrition Rate (%), Average Tenure, and Average Salary.
- **FR-02 (Interactive Slicing)**: The system shall allow users to slice all visual metrics dynamically by Department, Job Role, Gender, Age Group, and OverTime status.
- **FR-03 (Attrition Driver Analysis)**: The dashboard shall visualize the correlation between Attrition and non-demographic variables including Distance From Home, Monthly Income, OverTime, and Job Satisfaction.
- **FR-04 (Cross-Filtering)**: Selecting a specific bar or chart segment (e.g., "Sales Department") must cross-filter all other visuals on the dashboard page in real time.
- **FR-05 (Automated Alerts)**: The system shall automate a monthly report trigger, sending summary updates via email/Teams whenever new month-end workforce data is loaded.

# 6. Non-Functional Requirements (NFR)
- **NFR-01 (Performance)**: Dashboard page visuals must load and update within < 2 seconds upon filter selection.
- **NFR-02 (Usability)**: Layouts must follow high-contrast visual design rules with clear visual hierarchy (KPI cards top-left, primary charts middle, detailed tables bottom).
- **NFR-03 (Security & Privacy)**: Personally Identifiable Information (PII) must be masked or aggregated to ensure privacy compliance.
- **NFR-04 (Maintainability)**: Data models must follow a normalized Star Schema layout with clear measure formatting.

# 7. Key Business Metrics & Calculations
To ensure metric accuracy across all tools, the following definitions are established:

$$\text{Attrition Rate (\%)} = \frac{\text{Total Employees Left (Attrition = 'Yes')}}{\text{Total Headcount}} \times 100$$

$$\text{Average Tenure (Years)} = \frac{\sum \text{Years At Company}}{\text{Total Headcount}}$$

$$\text{Comp Ratio / Salary Index} = \frac{\text{Employee Monthly Income}}{\text{Job Role Average Income}}$$

# 8. Acceptance Criteria

| Requirement | Acceptance Criteria | Pass/Fail Standard |
| :---     | :---    | :---    |
| Data Integrity     | Total headcount in Power BI matches raw CSV count exactly (1,470 records).   | Must equal 1,470    |
| Attrition Formula     | Overall calculated Attrition Rate matches target calculation (16.12%).     | Must equal 16.12%     |
| Filtering Behavior     | Selecting "Sales" dynamically filters Attrition Rate to reflect Sales Attrition (~20.6%).     | Dynamic update verified     |
| Export/Usability     | Users can export clean, aggregated underlying table data to CSV/Excel.     | Functioning export     |

# 9. Risks & Contingencies
- Data Staleness: Manual CSV imports risk outdated data.
    - Mitigation: Documented standard operating procedure for monthly file updates in the Technical Handoff Document.
- Tool Limitations: Streamlit may render complex layouts slower than Power BI on large datasets.
    - Mitigation: Utilize Pandas caching (@st.cache_data) for high-performance rendering.