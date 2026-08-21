import random, uuid
from datetime import datetime, timedelta, timezone

class Store:
    def __init__(self): self.transactions=[]; self.users={}; self.alerts=[]
    def seed(self):
        if self.transactions: return
        self.users['demo@riskguard.ai']={'id':'demo-user','email':'demo@riskguard.ai','name':'Demo Analyst','password':'Demo@123'}
        cities=['Mumbai','Bengaluru','Delhi','Pune','Hyderabad','Chennai','Kolkata','Jaipur']
        for i in range(1000):
            suspicious=random.random()<.13; amount=round(random.uniform(30000,240000) if suspicious else random.lognormvariate(7.6,.65),2)
            score=min(99, max(3, int((random.uniform(60,94) if suspicious else random.uniform(4,50)))))
            level='High' if score>60 else 'Medium' if score>30 else 'Low'
            txn={'id':str(uuid.uuid4()), 'transaction_id':f'TXN-{100000+i}', 'customer_id':f'CUST-{random.randint(1000,1099)}', 'amount':amount, 'transaction_type':random.choice(['Payment','Transfer','Refund']), 'payment_method':random.choice(['Card','UPI','Net Banking','Wallet']), 'location':random.choice(cities), 'device_id':f'DEV-{random.randint(1,280)}', 'transaction_time':(datetime.now(timezone.utc)-timedelta(hours=random.randint(0,720))).isoformat(), 'previous_frequency':random.randint(0,14), 'risk_score':score, 'risk_level':level, 'confidence':round(random.uniform(.78,.98)*100,1), 'recommended_action':'Block' if level=='High' else 'Review' if level=='Medium' else 'Approve', 'status':'Blocked' if level=='High' else 'Review' if level=='Medium' else 'Approved', 'anomaly':suspicious, 'factors':[], 'explanation':'Historical transaction assessed by RiskGuard AI.'}
            self.transactions.append(txn)
            if level=='High': self.alerts.append({'id':str(uuid.uuid4()),'transaction_id':txn['id'],'reference':txn['transaction_id'],'severity':'Critical' if score>80 else 'High','reason':'Elevated transaction risk score','reviewed':False,'created_at':txn['transaction_time']})
    def add(self,t):
        self.transactions.insert(0,t)
        if t['risk_level']=='High': self.alerts.insert(0, {'id':str(uuid.uuid4()),'transaction_id':t['id'],'reference':t['transaction_id'],'severity':'Critical' if t['risk_score']>80 else 'High','reason':t['explanation'],'reviewed':False,'created_at':t['transaction_time']})
store=Store()
