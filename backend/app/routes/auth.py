from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, field_validator
from datetime import datetime, timedelta, timezone
import base64, hashlib, hmac, json, os, uuid
from ..services.store import store
router=APIRouter(prefix='/auth',tags=['Auth']); SECRET=os.getenv('JWT_SECRET','riskguard-development-secret')
class Creds(BaseModel):
 email:str; password:str; name:str='Risk Analyst'
 @field_validator('email')
 @classmethod
 def validate_email(cls,value):
  if '@' not in value or '.' not in value.rsplit('@',1)[-1]: raise ValueError('Enter a valid email address')
  return value.lower().strip()
def token(user):
 def part(value): return base64.urlsafe_b64encode(json.dumps(value,separators=(',',':')).encode()).rstrip(b'=').decode()
 header=part({'alg':'HS256','typ':'JWT'}); payload=part({'sub':user['id'],'email':user['email'],'exp':int((datetime.now(timezone.utc)+timedelta(hours=12)).timestamp())})
 signature=base64.urlsafe_b64encode(hmac.new(SECRET.encode(),f'{header}.{payload}'.encode(),hashlib.sha256).digest()).rstrip(b'=').decode()
 return f'{header}.{payload}.{signature}'
@router.post('/register')
def register(c:Creds):
 if c.email in store.users: raise HTTPException(409,'Account already exists')
 u={'id':str(uuid.uuid4()),'email':c.email,'name':c.name,'password':c.password};store.users[c.email]=u;return {'token':token(u),'user':{'email':u['email'],'name':u['name']}}
@router.post('/login')
def login(c:Creds):
 u=store.users.get(c.email)
 if not u or u['password']!=c.password: raise HTTPException(401,'Invalid email or password')
 return {'token':token(u),'user':{'email':u['email'],'name':u['name']}}
