import glob
import os
import pandas as pd
path='C:\\Users\\Srinivas Ryakala\\Desktop\\data'
files=glob.glob(path+'/*.csv')
print(os.path.exists(path))
print(files)
li=[]
for f in files:
    temp_df=pd.read_csv(f)
    li.append(temp_df)
    print(f'Successfully created dataframe for {f} with shape {temp_df.shape}')
df = pd.concat(li, axis=0)
print(df.shape)
df.head()