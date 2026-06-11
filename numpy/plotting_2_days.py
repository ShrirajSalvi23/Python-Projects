import matplotlib.pyplot as plt
import pandas as pd

path="C:/Users/HP/Desktop/Shriraj/numpy/abg20260501vmin.MIN"
df = pd.read_csv(path,skiprows=21,header=None,sep=r'\s+')

path1="C:/Users/HP/Desktop/Shriraj/numpy/abg20260502vmin.MIN"
df1= pd.read_csv(path1,skiprows=21,header=None,sep=r'\s+')

result = pd.concat([df, df1], ignore_index=True)
print(result)

result['DateTime'] = result[0] + ':' + result[1]
result['DateTime'] = pd.to_datetime(result['DateTime'] , format= '%Y-%m-%d:%H:%M:%S.%f')
# print(df['DateTime'])

fig, axs = plt.subplots(4, 1)
axs[0].plot(result['DateTime'],result[3],color='g' ,label='H')
axs[0].legend(loc='upper right')

axs[1].plot(result['DateTime'],result[4],color='r',label='D')
axs[1].legend(loc='upper right')

axs[2].plot(result['DateTime'],result[5],color='y',label='Z')
axs[2].legend(loc='upper right')


axs[3].plot(result['DateTime'],result[6],label='F')
axs[3].legend(loc='upper right')
plt.show()



