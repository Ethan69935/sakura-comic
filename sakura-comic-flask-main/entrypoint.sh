#!/bin/sh
set -e

# 等待数据库启动
host="db"
port=3306

echo "Waiting for database ${host}:${port}..."

while ! nc -z ${host} ${port}; do
  sleep 1
done

echo "Database is up - running migrations/import if needed"

# 运行 flask
exec flask run --host=0.0.0.0
