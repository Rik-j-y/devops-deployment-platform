from db import get_connection

conn = get_connection()

try:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users")

        result = cursor.fetchall()

        for user in result:
            print(f"ID:{user[0]}")
            print(f"用户名:{user[1]}")
            print(f"年龄:{user[2]}")
            print("------------------")

        cursor.close()

finally:
        conn.close()
