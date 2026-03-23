import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="test",
        user="postgres",
        password=""
    )
    print("Ket noi thanh cong den PostgreSQL!")

    cur = conn.cursor()

    cur.execute("SELECT * FROM person LIMIT 10;")
    rows = cur.fetchall()

    for row in rows:
        print(row)

    cur.close()
    conn.close()

except Exception as e:
    print("Loi ket noi hoac truy van:", e)