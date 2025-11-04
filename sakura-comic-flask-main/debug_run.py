import logging
from app.factory import create_app

# 创建 app（DEVELOPMENT 环境以便更详细日志）
app = create_app(env='DEVELOPMENT')

# 配置文件日志输出到 flask_debug.log
handler = logging.FileHandler('flask_debug.log', encoding='utf-8')
handler.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s')
handler.setFormatter(formatter)
app.logger.addHandler(handler)
app.logger.setLevel(logging.DEBUG)

if __name__ == '__main__':
    # 以 debug 模式运行（会打印 tracebacks）
    app.run(host='127.0.0.1', port=5000, debug=True)
