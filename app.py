import pandas as pd
import streamlit as st

st.set_page_config(page_title="Employee Productivity Trends", layout="wide")
# Load CSS
with open(".streamlit/style.css") as f:
    css = f.read()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)
st.title("Employee Productivity Trends Dashboard")

# Cleaned data load karein
df = pd.read_csv("cleaned_employee_productivity.csv")
df.columns = df.columns.str.strip()

hours_col = [c for c in df.columns if "Hour" in c and "Week" in c][0]
prod_col = [c for c in df.columns if "Product" in c][0]
sal_col = [c for c in df.columns if "Salary" in c][0]

# Sidebar filter
departments = ["All"] + sorted(df["Department"].dropna().unique().tolist())
selected_dept = st.sidebar.selectbox("Select Department", departments)

filtered_df = (
    df if selected_dept == "All" else df[df["Department"] == selected_dept]
)

# Top KPI metrics
col1, col2, col3 = st.columns(3)
col1.metric("Avg Productivity Score", round(filtered_df[prod_col].mean(), 1))
col2.metric("Avg Salary (USD)", f"${int(filtered_df[sal_col].mean()):,}")
col3.metric(
    "High Burnout Risk", int((filtered_df["Burnout_Risk"] == "High").sum())
)
# Two charts in one row
chart1, chart2 = st.columns(2)

with chart1:
    st.subheader("Productivity by Department")
    dept_prod = filtered_df.groupby("Department")[prod_col].mean().round(2)
    st.bar_chart(dept_prod)

with chart2:
    st.subheader("Salary by Department")
    dept_sal = filtered_df.groupby("Department")[sal_col].mean().round(0)
    st.bar_chart(dept_sal)

# Employee table
st.subheader("Employee Data")
st.dataframe(filtered_df, use_container_width=True)

# Two charts in one row
chart1, chart2 = st.columns(2)

with chart1:
    st.subheader("Productivity by Department")
    dept_prod = filtered_df.groupby("Department")[prod_col].mean().round(2)
    st.bar_chart(dept_prod)

with chart2:
    st.subheader("Salary by Department")
    dept_sal = filtered_df.groupby("Department")[sal_col].mean().round(0)
    st.bar_chart(dept_sal)

# Employee table
st.subheader("Employee Data")
st.dataframe(filtered_df, use_container_width=True)
