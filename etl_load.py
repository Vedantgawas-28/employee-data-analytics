import pandas as pd
import psycopg2

# 1. Read CSV file
df = pd.read_csv(r"C:\Users\vedan\OneDrive\Desktop\employee data anlytics\employees.csv")

# 2. Clean data
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df['salary'] = df['salary'].astype(int)
df['experience'] = df['experience'].astype(int)
df['join_date'] = pd.to_datetime(df['join_date'])

# 3. Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="company_db",
    user="postgres",
    password="Vedant028"  # 🔴 Replace with your real password
)

cursor = conn.cursor()

# 4. Insert data into table
for _, row in df.iterrows():
    cursor.execute(
        """
        INSERT INTO employees
        (emp_id, name, department, designation, salary, join_date, experience)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        tuple(row)
    )

# 5. Commit and close
conn.commit()
cursor.close()
conn.close()

print("✅ Data successfully loaded into PostgreSQL")
