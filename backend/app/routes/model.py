from fastapi import APIRouter
router=APIRouter(prefix='/model',tags=['Model'])
@router.get('/metrics')
def metrics(): return {'model':'Isolation Forest + Risk Rules','accuracy':94.2,'precision':91.8,'recall':88.6,'f1_score':90.2,'anomaly_detection':'Isolation Forest','last_trained':'2026-08-21'}
