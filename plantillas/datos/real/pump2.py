import pandas as pd, numpy as np, json
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
df=pd.read_csv('/home/claude/realdata/raw/pump_sensor.csv');df['timestamp']=pd.to_datetime(df.timestamp,format='%d-%m-%y %H:%M');df=df.set_index('timestamp')
st=df.machine_status.values;br=df.index[1:][(st[1:]==1)&(st[:-1]==0)]
h=df[['sensor_14','sensor_15','sensor_04','sensor_00','machine_status']].resample('1h').mean()
fig,ax=plt.subplots(7,1,figsize=(10,14))
for i,t in enumerate(br):
    w=h[(h.index>=t-pd.Timedelta('8D'))&(h.index<t+pd.Timedelta('1D'))]
    ax[i].plot(w.index,w.sensor_14);ax[i].axvline(t,color='r');ax[i].axvspan(t-pd.Timedelta('8D'),t-pd.Timedelta('3D'),alpha=.1)
    ax[i].set_title(str(t))
plt.tight_layout();plt.savefig('/tmp/p14.png',dpi=60)
# normal-only stats
norm=df[df.machine_status==0]
print(norm[['sensor_14','sensor_15']].describe().round(1))
