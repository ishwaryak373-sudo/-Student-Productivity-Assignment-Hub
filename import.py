import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Productivity Assistant", layout="wide")

# -------------------------------
# INITIAL SETUP
# -------------------------------
if "tasks" not in st.session_state:
    st.session_state["tasks"] = []

st.title("🎯 Student Productivity Assistant")

# -------------------------------
# ADD NEW TASK
# -------------------------------
st.header("➕ Add New Task")
with st.form("add_task_form"):
    col1, col2, col3 = st.columns(3)
    with col1:
        task_name = st.text_input("Task Name")
    with col2:
        subject = st.text_input("Subject / Category")
    with col3:
        status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])
    
    submit = st.form_submit_button("Add Task")

if submit and task_name.strip() != "":
    new_task = {"Task": task_name, "Subject": subject, "Status": status}
    st.session_state.tasks.append(new_task)
    st.success(f"✅ Task '{task_name}' added successfully!")
    st.rerun()

# -------------------------------
# DISPLAY EXISTING TASKS
# -------------------------------
st.header("📋 Task List")

if len(st.session_state.tasks) == 0:
    st.info("No tasks added yet. Use the form above to add one.")
else:
    df = pd.DataFrame(st.session_state.tasks)
    edited_df = st.data_editor(df, num_rows="dynamic", use_container_width=True)
    st.session_state.tasks = edited_df.to_dict(orient="records")

# -------------------------------
# VISUALIZE PROGRESS
# -------------------------------
st.header("📊 Productivity Insights")

if len(st.session_state.tasks) > 0:
    status_count = pd.DataFrame(df["Status"].value_counts()).reset_index()
    status_count.columns = ["Status", "Count"]
    fig = px.pie(status_count, names="Status", values="Count", title="Task Completion Status")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("Add some tasks to see your progress!")

# -------------------------------
# CLEAR ALL TASKS
# -------------------------------
if st.button("🗑️ Clear All Tasks"):
    st.session_state.tasks = []
    st.rerun()