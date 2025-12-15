import streamlit as st
import sqlite3
import pandas as pd

# Path to the database (relative to this file)
DB_PATH = "../backend/hospital.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def get_patients():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM patients", conn)
    conn.close()
    return df

def get_patient_data(patient_id: int):
    conn = get_connection()

    patient = pd.read_sql_query(
        f"SELECT * FROM patients WHERE patient_id = {patient_id}",
        conn
    )

    visits = pd.read_sql_query(
        f"SELECT * FROM visits WHERE patient_id = {patient_id}",
        conn
    )

    labs = pd.read_sql_query(
        f"SELECT * FROM lab_results WHERE patient_id = {patient_id}",
        conn
    )

    prescriptions = pd.read_sql_query(
        f"SELECT * FROM prescriptions WHERE patient_id = {patient_id}",
        conn
    )

    conn.close()
    return patient, visits, labs, prescriptions


def main():
    st.set_page_config(page_title="HealthFusion Dashboard", layout="wide")
    st.title("🩺 HealthFusion – Patient Dashboard")

    # Load all patients
    patients_df = get_patients()

    if patients_df.empty:
        st.warning("No patients found in the database. Did you run seed_data.py?")
        return

    # Sidebar – select patient by name
    st.sidebar.header("Select Patient")
    selected_name = st.sidebar.selectbox(
        "Patient",
        patients_df["name"].tolist()
    )

    # Get selected patient's row
    selected_row = patients_df[patients_df["name"] == selected_name].iloc[0]
    patient_id = int(selected_row["patient_id"])

    # Top section – patient overview
    st.subheader("👤 Patient Overview")
    st.write(f"**Name:** {selected_row['name']}")
    st.write(f"**Age:** {selected_row['age']}")
    st.write(f"**Gender:** {selected_row['gender']}")
    st.write(f"**Phone:** {selected_row['phone']}")
    st.write(f"**Address:** {selected_row['address']}")

    # Load detailed data for tabs
    patient, visits, labs, prescriptions = get_patient_data(patient_id)

    st.markdown("---")

    # Tabs for better navigation
    tabs = st.tabs(["📅 Visits", "🧪 Lab Results", "💊 Prescriptions"])

    # Quick stats row
    col1, col2, col3 = st.columns(3)

    # Total visits
    total_visits = len(visits)
    last_visit_date = visits["visit_date"].max() if not visits.empty else "N/A"
    col1.metric("Total Visits", total_visits)
    col2.metric("Last Visit Date", last_visit_date)

    # Number of lab tests
    total_labs = len(labs)
    col3.metric("Lab Tests Done", total_labs)

    st.markdown("---")

    # --- Visits Tab ---
    with tabs[0]:
        st.subheader("📅 Visit History")
        if visits.empty:
            st.info("No visits found for this patient.")
        else:
            st.dataframe(visits)

    # --- Lab Results Tab ---
    with tabs[1]:
        st.subheader("🧪 Lab Test Results")
        if labs.empty:
            st.info("No lab results found for this patient.")
        else:
            st.dataframe(labs)

            # Simple trend chart for numeric lab values
            numeric_labs = labs.dropna(subset=["result_value"])
            if not numeric_labs.empty:
                st.markdown("#### 📈 Trend (Result Value Over Time)")
                numeric_labs["test_date"] = pd.to_datetime(numeric_labs["test_date"])

                # Let user pick which test to chart
                test_names = numeric_labs["test_name"].unique().tolist()
                selected_test = st.selectbox("Select test to plot", test_names)

                filtered = numeric_labs[numeric_labs["test_name"] == selected_test]
                filtered = filtered.sort_values("test_date")

                st.line_chart(
                    filtered.set_index("test_date")["result_value"]
                )

    # --- Prescriptions Tab ---
    with tabs[2]:
        st.subheader("💊 Prescription Records")
        if prescriptions.empty:
            st.info("No prescriptions found for this patient.")
        else:
            st.dataframe(prescriptions)

    st.markdown("---")
    st.subheader("➕ Add New Records")

    # --- Add New Visit ---
    with st.expander("Add New Visit"):
        with st.form("visit_form"):
            visit_date = st.date_input("Visit Date")
            doctor_name = st.text_input("Doctor Name")
            reason = st.text_input("Reason")
            notes = st.text_area("Notes")

            submit_visit = st.form_submit_button("Save Visit")

        if submit_visit:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO visits (patient_id, visit_date, doctor_name, reason, notes)
                VALUES (?, ?, ?, ?, ?)
            """, (patient_id, str(visit_date), doctor_name, reason, notes))
            conn.commit()
            conn.close()
            st.success("✅ New visit added! Click the 'Rerun' button or change patients to refresh the table.")

    # --- Add New Lab Result ---
    with st.expander("Add New Lab Result"):
        with st.form("lab_form"):
            test_name = st.text_input("Test Name")
            test_date = st.date_input("Test Date")
            result_value = st.number_input("Result Value", value=0.0)
            units = st.text_input("Units (e.g., mg/dL)")
            normal_range = st.text_input("Normal Range")
            comments = st.text_area("Comments")

            submit_lab = st.form_submit_button("Save Lab Result")

        if submit_lab:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO lab_results (patient_id, test_name, test_date, result_value, units, normal_range, comments)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (patient_id, test_name, str(test_date), result_value, units, normal_range, comments))
            conn.commit()
            conn.close()
            st.success("✅ New lab result added! Click 'Rerun' or change patients to refresh.")
        
if __name__ == "__main__":
    main()
