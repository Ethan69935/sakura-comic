import pymysql
import re
import sys

HOST = '127.0.0.1'
PORT = 3306
USER = 'root'
PASSWORD = 'MySql@2025'
DB = 'movie'

sqlfile = 'config/create_table.sql'


def clean_sql(raw_sql: str) -> str:
    """Remove block comments and decorative separator/comment lines from SQL text."""
    # remove /* ... */ block comments
    cleaned = re.sub(r'/\*.*?\*/', '', raw_sql, flags=re.S)
    lines = []
    for line in cleaned.splitlines():
        s = line.strip()
        if not s:
            continue
        # skip SQL single-line comments
        if s.startswith('--') or s.startswith('#') or s.startswith('//'):
            continue
        # skip decorative separator lines that contain long runs of hyphens
        if re.search(r'-{3,}', s):
            continue
        lines.append(line)
    return '\n'.join(lines)


try:
    conn = pymysql.connect(host=HOST, port=PORT, user=USER, password=PASSWORD, charset='utf8mb4', autocommit=True)
    cursor = conn.cursor()
    print('Connected to MySQL')
    # ensure database exists
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB} CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
    cursor.execute(f"USE {DB};")
    with open(sqlfile, 'r', encoding='utf-8') as f:
        raw = f.read()

    cleaned = clean_sql(raw)
    # split on semicolons; some SQL files may put semicolon at end only
    stmts = [s.strip() for s in cleaned.split(';') if s.strip()]
    print(f'Found {len(stmts)} executable statements')

    for i, stmt in enumerate(stmts, 1):
        try:
            # execute each statement
            cursor.execute(stmt)
            snippet = stmt.replace('\n', ' ')[:200]
            print(f'Executed statement {i}: {snippet}...')
        except Exception as e:
            print(f'Error executing statement {i}:', e)

    cursor.close()
    conn.close()
    print('Import complete')
except Exception as e:
    print('Failed to import SQL:', e)
    sys.exit(1)
