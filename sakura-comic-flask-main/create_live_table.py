import pymysql

DB_HOST = '127.0.0.1'
DB_PORT = 3306
DB_USER = 'root'
DB_PASS = 'MySql@2025'
DB_NAME = 'movie'

sql = '''
CREATE TABLE IF NOT EXISTS `sakura_live_session` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `stream_key` VARCHAR(128) NOT NULL,
  `user_id` INT NULL,
  `title` VARCHAR(255) NULL,
  `enabled` TINYINT(1) DEFAULT 1,
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_stream_key` (`stream_key`),
  KEY `idx_user_id` (`user_id`),
  CONSTRAINT `sakura_live_session_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `sakura_user` (`id`) ON UPDATE RESTRICT ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
'''

conn = pymysql.connect(host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASS, charset='utf8mb4', autocommit=True)
try:
    with conn.cursor() as cur:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
        cur.execute(f"USE `{DB_NAME}`;")
        cur.execute(sql)
        print('sakura_live_session created or already exists')
finally:
    conn.close()
