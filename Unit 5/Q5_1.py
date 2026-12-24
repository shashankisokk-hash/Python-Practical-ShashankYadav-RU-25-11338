# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np
from pathlib import Path
p=Path(__file__).parent
df=pd.DataFrame({'Order_ID':range(1,16),'Date':pd.date_range('2026-01-01',periods=15),'Region':['East','West','North']*5,'Category':['Food','Tech','Clothes']*5,'Product':['Rice','Mouse','Shirt']*5,'Units_Sold':range(2,17),'Unit_Price':[50,500,300]*5})
df.loc[2,'Units_Sold']=np.nan; df.loc[4,'Region']=None; df.loc[6,'Unit_Price']=np.nan
df=pd.concat([df,df.iloc[:2]],ignore_index=True); df.to_csv(p/'sales.csv',index=False)
df=df.drop_duplicates().copy()
for c in ['Units_Sold','Unit_Price']: df[c]=df[c].fillna(df[c].median())
for c in ['Region','Category','Product']: df[c]=df[c].fillna(df[c].mode()[0])
df['Total_Sales']=df['Units_Sold']*df['Unit_Price']
print(df.loc[df.Total_Sales>1000]); print(df.iloc[:5]); print(df.describe())
for c in ['Region','Category']: print(df.groupby(c)['Total_Sales'].agg(['sum','mean','count']))
df.to_csv(p/'cleaned_sales.csv',index=False)
