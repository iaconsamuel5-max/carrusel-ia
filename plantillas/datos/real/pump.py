import pandas as pd, numpy as np
df=pd.read_csv('/home/claude/realdata/raw/pump_sensor.csv');df['timestamp']=pd.to_datetime(df.timestamp,format='%d-%m-%y %H:%M');df=df.set_index('timestamp')
print(df.index.min(),df.index.max(),len(df))
st=df.machine_status.values;br=df.index[1:][(st[1:]==1)&(st[:-1]==0)];print('BROKEN',list(br))
sens=[c for c in df.columns if c.startswith('sensor')]
h=df[sens].resample('1h').mean()
res={}
for s in sens:
    leads=[]
    for t in br:
        base=h[s][(h.index>=t-pd.Timedelta('8D'))&(h.index<t-pd.Timedelta('3D'))]
        mu,sd=base.mean(),base.std()
        if not np.isfinite(sd) or sd==0: leads.append(np.nan);continue
        win=h[s][(h.index>=t-pd.Timedelta('3D'))&(h.index<t)]
        z=((win-mu)/sd).abs()
        # earliest time after which z>3 for at least 3 consecutive hours
        flag=(z>3).astype(int).rolling(3).sum()>=3
        if flag.any(): first=flag[flag].index[0]-pd.Timedelta('2h'); leads.append((t-first)/pd.Timedelta('1h'))
        else: leads.append(0)
    res[s]=leads
r=pd.DataFrame(res,index=[str(b) for b in br]).T
r['n_avisa']=(r>2).sum(axis=1);r['mediana_h']=r.iloc[:,:7].replace(0,np.nan).median(axis=1)
print(r.sort_values(['n_avisa','mediana_h'],ascending=False).head(12).round(1).to_string())
