from fastapi import APIRouter
from collections import Counter
from datetime import datetime
from ..services.store import store
router=APIRouter(prefix='/analytics',tags=['Analytics'])
@router.get('/dashboard')
def dashboard():
 ts=store.transactions;c=Counter(x['risk_level'] for x in ts); status=Counter(x['status'] for x in ts)
 dates=Counter(datetime.fromisoformat(x['transaction_time']).strftime('%b %d') for x in ts)
 return {'stats':{'total':len(ts),'safe':c['Low'],'medium':c['Medium'],'high':c['High'],'blocked':status['Blocked'],'average_risk':round(sum(x['risk_score'] for x in ts)/len(ts),1),'fraud_rate':round(c['High']/len(ts)*100,1)},'distribution':[{'name':k,'value':c[k]} for k in ['Low','Medium','High']],'timeline':[{'date':k,'transactions':v} for k,v in sorted(dates.items())[-10:]],'risk_trends':[{'name':k,'value':c[k]} for k in ['Low','Medium','High']]}
