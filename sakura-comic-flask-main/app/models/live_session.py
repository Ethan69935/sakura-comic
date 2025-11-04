from datetime import datetime
from app.extensions import db

class LiveSession(db.Model):
    __tablename__ = 'sakura_live_session'

    id = db.Column(db.Integer, primary_key=True)
    stream_key = db.Column(db.String(128), unique=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('sakura_user.id'), nullable=True)
    title = db.Column(db.String(255), nullable=True)
    enabled = db.Column(db.Boolean, default=True, nullable=False)
    create_time = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<LiveSession {self.id}>'
