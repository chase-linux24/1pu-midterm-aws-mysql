import mysql.connector

# Database connection configuration
conn = mysql.connector.connect(
    host="pu1-rds.c41m82ye2w5u.us-east-1.rds.amazonaws.com",
    user="admin",
    password="Admin1234!",
    database="pu1_database"
)

cursor = conn.cursor()

print("=" * 60)
print("        1PU DATABASE SCHEMA & DATA VIEWER")
print("=" * 60)

# Get all tables
cursor.execute("SHOW TABLES;")
tables = cursor.fetchall()

print(f"\nDatabase: pu1_database")
print(f"Tables found: {len(tables)}\n")

for (table_name,) in tables:
    print("=" * 60)
    print(f"  TABLE: {table_name}")
    print("=" * 60)

    # Show schema
    cursor.execute(f"DESCRIBE {table_name};")
    schema = cursor.fetchall()
    print(f"\n{'Field':<20} {'Type':<20} {'Null':<6} {'Key':<6} {'Default':<10} {'Extra'}")
    print("-" * 70)
    for row in schema:
        print(f"{str(row[0]):<20} {str(row[1]):<20} {str(row[2]):<6} {str(row[3]):<6} {str(row[4]):<10} {str(row[5])}")

    # Show data
    print(f"\n--- Data in {table_name} ---")
    cursor.execute(f"SELECT * FROM {table_name};")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    print()

cursor.close()
conn.close()
print("=" * 60)
print("Connection closed successfully.")
print("=" * 60)
