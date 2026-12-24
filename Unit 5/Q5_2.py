# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 5
# Question: 5.2

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).parent
subjects=['Python','Math','AI','DS','English']
rng=np.random.default_rng(42)
marks=np.clip(rng.integers(25,101,(25,1))+rng.integers(-8,9,(25,5)),0,100)
df=pd.DataFrame(marks,columns=subjects); df['Total']=df[subjects].sum(axis=1); df['Percentage']=df.Total/5
df['Grade']=pd.cut(df.Percentage,[-1,39.999,59.999,74.999,89.999,100],labels=['F','D','C','B','A'])
df.to_csv(p/'students.csv',index=False)
fig,ax=plt.subplots(); bars=ax.bar(subjects,df[subjects].mean(),label='Average marks'); ax.bar_label(bars,fmt='%.1f'); ax.set(title='Subject averages',ylabel='Marks',ylim=(0,100)); ax.grid(axis='y',alpha=.3); ax.legend(); fig.tight_layout(); fig.savefig(p/'bar_chart.png',dpi=300); plt.close(fig)
counts=df.Grade.value_counts(); counts=counts[counts>0]
fig,ax=plt.subplots(); ax.pie(counts,labels=counts.index,autopct='%1.1f%%',explode=[.1]+[0]*(len(counts)-1)); ax.set_title('Grade distribution'); ax.legend(title='Grades'); fig.tight_layout(); fig.savefig(p/'pie_chart.png',dpi=300); plt.close(fig)
fig,ax=plt.subplots(); ax.hist(df.Percentage,bins=10,range=(0,100),edgecolor='black',label='Students'); ax.set(title='Overall percentages',xlabel='Percentage',ylabel='Frequency'); ax.grid(axis='y',alpha=.3); ax.legend(); fig.tight_layout(); fig.savefig(p/'histogram.png',dpi=300); plt.close(fig)
