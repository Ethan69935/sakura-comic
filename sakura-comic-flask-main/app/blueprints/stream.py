from flask import Blueprint, jsonify, request
from app.extensions import db
from app.models.live_session import LiveSession

stream_bp = Blueprint('stream', __name__)

@stream_bp.route('/api/live/start', methods=['POST'])
def start_live():
    return jsonify({
        'rtmp': 'rtmp://localhost:1935/live/test',
        'hls': 'http://localhost:8080/hls/test.m3u8'
    })

@stream_bp.route('/api/live/stop', methods=['POST'])
def stop_live():
    return jsonify({'status': 'ok'})

@stream_bp.route('/stream/on_publish', methods=['POST'])
def on_publish():
    """
    RTMP推流认证接口
    Nginx-RTMP模块在推流前会调用此接口验证stream_key的有效性
    """
    stream_key = request.form.get('name')
    if not stream_key:
        return jsonify({'error': 'Missing stream key'}), 400

    # 查询数据库验证stream_key
    session = LiveSession.query.filter_by(stream_key=stream_key, enabled=True).first()
    if session:
        return jsonify({'status': 'ok'}), 200
    else:
        return jsonify({'error': 'Invalid stream key'}), 403
