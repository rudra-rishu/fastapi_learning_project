import jwt
import uuid
from datetime import datetime,timedelta,UTC

from config import admin_settings


def get_access_token(name,id,scopes):
    payload={
        "sub":str(id), # ye adimn ka id hai 
        "name":name,
        "jti":str(uuid.uuid4()), # ye token ka unique id hai 
        "exp":datetime.now(UTC) + timedelta(hours=1),
        "scopes":scopes
    }
    token = jwt.encode(payload, admin_settings.SECRET_KEY,admin_settings.HEADER_ALGO)
    return token