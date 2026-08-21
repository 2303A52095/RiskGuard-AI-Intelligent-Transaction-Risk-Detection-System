import numpy as np
from sklearn.ensemble import IsolationForest
from datetime import datetime
import uuid

# Deterministic synthetic baseline gives the anomaly detector meaningful normal behaviour.
rng=np.random.default_rng(42); baseline=np.c_[rng.lognormal(7.5,.75,1600), rng.poisson(3,1600), rng.integers(7,23,1600)]
model=IsolationForest(contamination=.12, random_state=42).fit(baseline)

def assess(d):
    hour=d.transaction_time.hour; amount=d.amount; frequency=d.previous_frequency; factors=[]; points=0
    pred=model.predict([[amount,frequency,hour]])[0]
    anomaly=bool(pred==-1)
    if amount>50000: points+=28; factors.append({'factor':'Unusually high amount','impact':28,'detail':f'₹{amount:,.0f} exceeds the high-value threshold.'})
    elif amount>15000: points+=12; factors.append({'factor':'Elevated amount','impact':12,'detail':f'₹{amount:,.0f} is above typical spend.'})
    if frequency>=8: points+=24; factors.append({'factor':'Rapid transaction frequency','impact':24,'detail':f'{frequency} recent attempts were detected.'})
    elif frequency>=4: points+=10; factors.append({'factor':'Increased activity','impact':10,'detail':f'{frequency} recent attempts were detected.'})
    if hour<5 or hour>23: points+=14; factors.append({'factor':'Unusual transaction time','impact':14,'detail':'Activity occurred outside normal customer hours.'})
    if d.device_id.upper().startswith('NEW') or d.device_id.upper().startswith('UNKNOWN'):
        points+=20; factors.append({'factor':'New or unknown device','impact':20,'detail':'The device has no trusted history.'})
    if d.location.lower() in ['international','unknown','vpn']: points+=18; factors.append({'factor':'Unusual location','impact':18,'detail':'Location differs from usual customer activity.'})
    if anomaly: points+=18; factors.append({'factor':'ML anomaly signal','impact':18,'detail':'Isolation Forest found an unusual feature pattern.'})
    score=min(100, max(2, points + int(min(amount/9000,14))))
    level='High' if score>60 else 'Medium' if score>30 else 'Low'; action='Block' if level=='High' else 'Review' if level=='Medium' else 'Approve'
    explanation=('Low risk: the transaction aligns with expected behaviour.' if not factors else f"{level} risk detected because " + ', '.join(x['factor'].lower() for x in factors[:3]) + '.')
    return {'id':str(uuid.uuid4()), **d.model_dump(mode='json'), 'risk_score':score, 'risk_level':level, 'confidence':round(min(98,76+len(factors)*5+(8 if anomaly else 0)),1), 'recommended_action':action, 'status':'Blocked' if action=='Block' else 'Review' if action=='Review' else 'Approved', 'anomaly':anomaly, 'factors':factors, 'explanation':explanation}
