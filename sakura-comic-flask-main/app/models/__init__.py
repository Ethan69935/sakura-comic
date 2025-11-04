# 导入所有模型，确保它们在应用启动时被注册
from .user import User
from .movtype import MovType
from .movinfo import MovInfo
from .movdetail import MovDetail
from .comment import Comment
from .user_collection import UserCollection
from .live_session import LiveSession

__all__ = [
    'User',
    'MovType',
    'MovInfo',
    'MovDetail',
    'Comment',
    'UserCollection',
    'LiveSession'
]
