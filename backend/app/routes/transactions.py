from fastapi import APIRouter, HTTPException
from ..schemas.transaction import TransactionInput, ActionInput
from ..services.store import store
from ..services.risk_engine import assess
from ..services.realtime import realtime
router=APIRouter(prefix='/transactions',tags=['Transactions'])
@router.post('/analyze')
async def analyze(d:TransactionInput):
 t=assess(d);store.add(t)
 await realtime.broadcast('transaction.analyzed',t)
 if t['risk_level']=='High': await realtime.broadcast('alert.created',{'transaction_id':t['id'],'reference':t['transaction_id'],'risk_score':t['risk_score'],'explanation':t['explanation']})
 return t
@router.get('')
def list_transactions(q:str='',risk:str='',status:str='',limit:int=100):
 ts=store.transactions
 if q: ts=[x for x in ts if q.lower() in x['transaction_id'].lower() or q.lower() in x['customer_id'].lower()]
 if risk: ts=[x for x in ts if x['risk_level'].lower()==risk.lower()]
 if status: ts=[x for x in ts if x['status'].lower()==status.lower()]
 return ts[:limit]
@router.get('/{txn_id}')
def detail(txn_id:str):
 t=next((x for x in store.transactions if x['id']==txn_id),None)
 if not t: raise HTTPException(404,'Transaction not found')
 return t
@router.put('/{txn_id}/action')
def action(txn_id:str, d:ActionInput):
 t=next((x for x in store.transactions if x['id']==txn_id),None)
 if not t: raise HTTPException(404,'Transaction not found')
 t['recommended_action']=d.action;t['status']={'Approve':'Approved','Review':'Review','Block':'Blocked'}[d.action];return t
