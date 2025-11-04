from app.factory import create_app
from app.extensions import db
from sqlalchemy import inspect

app = create_app(env='LOCAL_SQLITE')
with app.app_context():
    db.create_all()
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    print('Created/Existing tables:', tables)
    print('Using DB URI:', app.config['SQLALCHEMY_DATABASE_URI'])
