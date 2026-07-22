Document Title: HR Process & Workflow Automation Documentation
Platform: Microsoft Power Automate
Target Audience: HR Operations, Business Analysts, IT Administrators

# Workflow 1: Scheduled Monthly HR Analytics Distribution Flow
## 1. Business Context
Manual monthly reporting requires HR analysts to open Power BI, export executive summaries, compose emails, and notify department heads via Teams. This flow automates the end-to-end distribution cycle on the 1st of every month at 8:00 AM EST.

## 2. Trigger & Actions Setup
| Step # | Action Name | Connector | Parameters / Details |
| --- | --- | --- | --- |
| 01            | Recurrence | Schedule | Frequency: Month, Interval: 1, Start Time: 08:00:00Z |
| 02 | Refresh a Dataset | Power BI | Workspace: HR Operations, Dataset: HR_Analytics_Platform |
| 03 | Delay | Schedule | Delay Count: 5, Unit: Minutes (Wait for dataset refresh) |
| 04 | Export To File for Power BI Reports | Power BI | Report ID: HR_Exec_Overview, Export Format: PDF |
| 05 | Post message in a chat or channel | Microsoft Teams | Post as: Flow bot, Post in: Channel, Channel: HR Leadership |
| 06 | Send an email (V2) | Office 365 Outlook | To: hr-executives@company.com, Subject: Monthly HR Analytics Summary - Automated, Attachment: PowerBI_Export.pdf |

# Workflow 2: Automated Onboarding Request & Approval Flow
## 1. Business Context
When managers hire new employees, requesting hardware, system credentials, and orientation scheduling takes multiple follow-up emails. This workflow standardizes intake, manages approvals, and tracks items in a central repository.

## 2. Step-by-Step Flow Configuration
┌─────────────────────────────────────────────────────────────┐
│ 1. TRIGGER: When a new response is submitted (MS Forms)     │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. Get response details from Microsoft Forms                │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Create item in SharePoint List ("Onboarding Intakes")    │
│    • Employee Name, Role, Department, Start Date, Manager   │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 4. Start and wait for an approval (v2)                      │
│    • Approval Type: Approve/Reject - First to respond      │
│    • Assigned To: Manager Email                             │
└──────────────────────────────┬──────────────────────────────┘
                               │
                     ┌─────────┴─────────┐
                     ▼                   ▼
               [IF APPROVED]       [IF REJECTED]
                     │                   │
                     │                   └─► Update SharePoint Status: "Rejected"
                     │                       Send Email to HR Requester
                     ▼
  ┌─────────────────────────────────────────────────────────┐
  │ Update SharePoint Status: "Approved"                    │
  │ Post Teams Message to #IT-Provisioning Channel          │
  │ Send Confirmation Email with Orientation Schedule to HR │
  └─────────────────────────────────────────────────────────┘