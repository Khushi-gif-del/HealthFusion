import sqlite3

def seed():
    conn = sqlite3.connect("hospital.db")
    cur = conn.cursor()

    # ---- Patients ----
    patients = [
        ("Rahul Sharma", 45, "Male", "9876543210", "Bengaluru"),
        ("Priya Singh", 32, "Female", "9876500000", "Mysuru"),
        ("Arjun Patel", 55, "Male", "9876511111", "Hubballi"),
        ("Neha Verma", 29, "Female", "9876522222", "Belagavi"),
        ("Suresh R", 60, "Male", "9876533333", "Bengaluru"),
    ]

    cur.executemany("""
    INSERT INTO patients (name, age, gender, phone, address)
    VALUES (?, ?, ?, ?, ?)
    """, patients)

    # ---- Visits ----
    visits = [
        (1, "2025-11-01", "Dr. Kumar", "Chest pain", "ECG advised"),
        (1, "2025-11-10", "Dr. Kumar", "Follow-up", "Stable, continue meds"),
        (2, "2025-11-05", "Dr. Reddy", "Fever", "Likely viral infection"),
        (3, "2025-11-03", "Dr. Rao", "High BP", "Started BP medication"),
        (4, "2025-11-08", "Dr. Mehta", "Migraine", "Pain management advised"),
        (5, "2025-11-02", "Dr. Kumar", "Health checkup", "Routine tests done"),
    ]

    cur.executemany("""
    INSERT INTO visits (patient_id, visit_date, doctor_name, reason, notes)
    VALUES (?, ?, ?, ?, ?)
    """, visits)

    # ---- Lab Results ----
    labs = [
        (1, "Fasting Blood Sugar", "2025-11-02", 130, "mg/dL", "70-110", "Slightly high"),
        (1, "Cholesterol", "2025-11-02", 220, "mg/dL", "<200", "High cholesterol"),
        (2, "CBC", "2025-11-06", 1, "", "Normal", "All values normal"),
        (3, "Fasting Blood Sugar", "2025-11-04", 150, "mg/dL", "70-110", "High sugar"),
        (3, "HbA1c", "2025-11-04", 7.2, "%", "<5.7", "Diabetic range"),
        (5, "LFT", "2025-11-03", 1, "", "Normal", "Normal liver function"),
    ]

    cur.executemany("""
    INSERT INTO lab_results (patient_id, test_name, test_date, result_value, units, normal_range, comments)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, labs)

    # ---- Prescriptions ----
    prescriptions = [
        (1, "Atorvastatin", "10 mg", "Once daily", "2025-11-03", "2026-11-03"),
        (1, "Aspirin", "75 mg", "Once daily", "2025-11-03", "2026-11-03"),
        (3, "Metformin", "500 mg", "Twice daily", "2025-11-05", "2026-11-05"),
        (3, "Amlodipine", "5 mg", "Once daily", "2025-11-05", "2026-11-05"),
        (4, "Paracetamol", "500 mg", "Thrice daily", "2025-11-08", "2025-11-10"),
        (5, "Multivitamin", "1 tablet", "Once daily", "2025-11-02", "2025-12-02"),
    ]

    cur.executemany("""
    INSERT INTO prescriptions (patient_id, drug_name, dosage, frequency, start_date, end_date)
    VALUES (?, ?, ?, ?, ?, ?)
    """, prescriptions)

    conn.commit()
    conn.close()
    print("Seed data inserted successfully!")

if __name__ == "__main__":
    seed()