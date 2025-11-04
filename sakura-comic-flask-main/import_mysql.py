import pymysql
import os

SQL_FILE = os.path.join(os.path.dirname(__file__), 'config', 'create_table.sql')

# 请确保下面凭据与你的 MySQL 相符
DB_HOST = '127.0.0.1'
DB_PORT = 3306
DB_USER = 'root'
DB_PASS = 'MySql@2025'
DB_NAME = 'movie'

def load_sql(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    # 去掉可能存在的 ```sql 或 ``` 包裹
    text = text.replace('```sql', '')
    text = text.replace('```', '')
    # 移除行注释行（以 -- 开头）和空行
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith('--'):
            continue
        lines.append(line)
    text = '\n'.join(lines)
    # 简单按分号分割语句（假设语句用 ; 结尾）
    stmts = []
    cur = []
    for line in text.splitlines():
        cur.append(line)
        if line.strip().endswith(';'):
            stmts.append('\n'.join(cur))
            cur = []
    if cur:
        stmts.append('\n'.join(cur))
    return stmts


def main():
    stmts = load_sql(SQL_FILE)
    conn = pymysql.connect(host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASS, charset='utf8mb4', autocommit=True)
    try:
        with conn.cursor() as cur:
            cur.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
            cur.execute(f"USE `{DB_NAME}`;")
            for i, s in enumerate(stmts, 1):
                try:
                    cur.execute(s)
                except Exception as e:
                    print(f"Statement {i} failed:\n{s[:200]}...\nError: {e}")
            print('Done executing SQL statements')
    finally:
        conn.close()

if __name__ == '__main__':
    main()
