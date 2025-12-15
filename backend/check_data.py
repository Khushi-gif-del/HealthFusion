import sqlite3
import pandas as pd

conn = sqlite3.connect("hospital.db")

patients = pd.read_sql_query("SELECT * FROM patients", conn)
print(patients)

conn.close()