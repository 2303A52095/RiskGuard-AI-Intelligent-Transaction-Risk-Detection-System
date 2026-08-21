from fastapi import APIRouter, HTTPException
from ..services.store import store
router=APIRouter(prefix='/alerts',tags=['Alerts'])
@router.get('')
def list_alerts(): return store.alerts[:100]
@router.put('/{alert_id}/review')
def review(alert_id:str):
 a=next((x for x in store.alerts if x['id']==alert_id),None)
 if not a: raise HTTPException(404,'Alert not found')
 a['reviewed']=True;return a
