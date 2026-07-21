import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="HR Operations Analytics Platform",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- DATA LOADING & CACHING ---
@st.cache_data
def load_data():
    # Construct relative path to data folder
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "..", "data", "cleaned_hr_data.csv")
    
    df = pd.read_csv(data_path)
    return df

try:
    df_raw = load_data()
except Exception as e:
    st.error(f"Error loading dataset: {e}. Ensure 'cleaned_hr_data.csv' is in the data folder.")
    st.stop()

# --- SIDEBAR FILTERS ---
st.sidebar.header("🔍 Executive Filters")

# Department Filter
departments = ["All"] + sorted(list(df_raw["Department"].unique()))
selected_dept = st.sidebar.selectbox("Department", departments)

# Gender Filter
genders = ["All"] + sorted(list(df_raw["Gender"].unique()))
selected_gender = st.sidebar.selectbox("Gender", genders)

# Overtime Filter
overtime_options = ["All"] + sorted(list(df_raw["OverTime"].unique()))
selected_overtime = st.sidebar.selectbox("OverTime Status", overtime_options)

# Filter Dataframe based on selections
df_filtered = df_raw.copy()

if selected_dept != "All":
    df_filtered = df_filtered[df_filtered["Department"] == selected_dept]
if selected_gender != "All":
    df_filtered = df_filtered[df_filtered["Gender"] == selected_gender]
if selected_overtime != "All":
    df_filtered = df_filtered[df_filtered["OverTime"] == selected_overtime]

# --- MAIN DASHBOARD HEADER ---
st.title("👥 HR Operations & Workforce Analytics Platform")
st.markdown("Interactive executive oversight dashboard tracking attrition, compensation, and employee retention indicators.")
st.divider()

# --- TOP-LEVEL KPI METRICS ---
total_emp = len(df_filtered)
attrition_count = df_filtered["Attrition_Flag"].sum()
attrition_rate = (attrition_count / total_emp * 100) if total_emp > 0 else 0.0
avg_salary = df_filtered["MonthlyIncome"].mean() if total_emp > 0 else 0.0
avg_tenure = df_filtered["YearsAtCompany"].mean() if total_emp > 0 else 0.0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Employees", f"{total_emp:,}")
col2.metric("Attrition Count", f"{attrition_count:,}")
col3.metric("Attrition Rate", f"{attrition_rate:.1f}%")
col4.metric("Avg Monthly Income", f"${avg_salary:,.0f}")
col5.metric("Avg Tenure", f"{avg_tenure:.1f} Yrs")

st.divider()

# --- VISUALIZATIONS SECTION ---
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Departmental Attrition Distribution")
    dept_attr = df_filtered.groupby("Department")["Attrition_Flag"].agg(["sum", "count"]).reset_index()
    dept_attr["Attrition Rate (%)"] = (dept_attr["sum"] / dept_attr["count"]) * 100
    
    fig_dept = px.bar(
        dept_attr, 
        x="Department", 
        y="Attrition Rate (%)",
        color="Department",
        text_auto=".1f",
        labels={"Attrition Rate (%)": "Attrition Rate (%)"},
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_dept.update_layout(showlegend=False, yaxis_range=[0, 35])
    st.plotly_chart(fig_dept, use_container_width=True)

with row1_col2:
    st.subheader("OverTime Impact on Attrition")
    ot_attr = df_filtered.groupby("OverTime")["Attrition_Flag"].agg(["sum", "count"]).reset_index()
    ot_attr["Attrition Rate (%)"] = (ot_attr["sum"] / ot_attr["count"]) * 100
    
    fig_ot = px.bar(
        ot_attr, 
        x="OverTime", 
        y="Attrition Rate (%)",
        color="OverTime",
        text_auto=".1f",
        color_discrete_sequence=["#2E86AB", "#A23B72"]
    )
    fig_ot.update_layout(showlegend=False, yaxis_range=[0, 40])
    st.plotly_chart(fig_ot, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("Monthly Income Distribution by Job Role")
    fig_box = px.box(
        df_filtered, 
        x="JobRole", 
        y="MonthlyIncome",
        color="JobRole",
        points="outliers"
    )
    fig_box.update_layout(showlegend=False, xaxis_tickangle=-45)
    st.plotly_chart(fig_box, use_container_width=True)

with row2_col2:
    st.subheader("Job Satisfaction vs. Attrition Rate")
    sat_attr = df_filtered.groupby("JobSatisfaction")["Attrition_Flag"].agg(["sum", "count"]).reset_index()
    sat_attr["Attrition Rate (%)"] = (sat_attr["sum"] / sat_attr["count"]) * 100
    sat_attr["Satisfaction Level"] = sat_attr["JobSatisfaction"].map({1: "1-Low", 2: "2-Medium", 3: "3-High", 4: "4-Very High"})
    
    fig_sat = px.line(
        sat_attr, 
        x="Satisfaction Level", 
        y="Attrition Rate (%)",
        markers=True,
        line_shape="linear"
    )
    fig_sat.update_traces(line_color="#E63946", line_width=3)
    st.plotly_chart(fig_sat, use_container_width=True)

st.divider()

# --- DATA TABLE EXPANDER ---
with st.expander("📄 View Filtered Underlying Workforce Data"):
    st.dataframe(
        df_filtered[["EmployeeNumber", "Department", "JobRole", "Gender", "MonthlyIncome", "YearsAtCompany", "OverTime", "Attrition"]],
        use_container_width=True
    )