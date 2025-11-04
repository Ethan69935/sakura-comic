import pymysql
import secrets

DB_HOST = '127.0.0.1'
DB_PORT = 3306
DB_USER = 'root'
DB_PASS = 'MySql@2025'
DB_NAME = 'movie'

def main():
    key = secrets.token_urlsafe(16)
    conn = pymysql.connect(host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASS, charset='utf8mb4', autocommit=True)
    try:
        with conn.cursor() as cur:
            cur.execute(f"USE `{DB_NAME}`;")
            cur.execute("INSERT INTO sakura_live_session (stream_key, enabled) VALUES (%s, 1)", (key,))
            print('inserted stream_key:', key)
    finally:
        conn.close()

if __name__ == '__main__':
    main()
