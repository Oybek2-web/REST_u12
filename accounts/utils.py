from datetime import timedelta, datetime

import jwt

from config import settings


def create_jwt_token(user):
    payload={
        'user_id':user.id,
        'exp':datetime.utcnow()+timedelta(minutes=2),
        'iat':datetime.utcnow()
    }
    token=jwt.encode(payload,settings.SECRET_KEY,algorithm='HS256')
    return token