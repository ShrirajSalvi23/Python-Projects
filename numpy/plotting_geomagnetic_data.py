import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd


path="C:/Users/HP/Desktop/Shriraj/numpy/abg20260501vmin.MIN"
df = pd.read_csv(path,skiprows=21,header=None,sep=r'\s+')

df.columns = ["Date","time","julian day","H","D","Z","F"]

df['DateTime'] = df['Date'] + ':' + df['time']

df = df[["DateTime", 'H', 'D','Z','F']]
print(df)

df['DateTime'] = pd.to_datetime(df['DateTime'] , format= '%Y-%m-%d:%H:%M:%S.%f')
# print(df['DateTime'] )


# fig.title("Geomagnetic Data")

fig, axs = plt.subplots(4, 1)
plt.suptitle('Geomag Data')

# axs[0].hist(df['H'], bins=30, color='green', edgecolor='black')
axs[0].plot(df['DateTime'], df['H'],color='g' ,label='H')
axs[0].legend(loc='upper right')
axs[0].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[0].set_xlim(min(df['DateTime']), max(df['DateTime']))
# axs[0].xlabel("X-Axis Label")  # Sets the x-axis label
axs[0].set_xlabel("Time In Minute for 24 Hours")  # Sets the x-axis label for this specific Axes
axs[0].set_ylabel("H[nT]")
axs[0].grid(True)
plt.minorticks_on()
# lt.grid(True)



# axs[1].hist(df['D'], bins=30, color='red', edgecolor='black')
axs[1].plot(df['DateTime'], df['D'],color='r',label='D')
axs[1].legend(loc='upper right')
axs[1].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[1].set_xlim(min(df['DateTime']), max(df['DateTime']))
axs[1].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[1].set_ylabel("D[nT]")
# plt.grid(True)
axs[1].grid(True)
plt.minorticks_on()

# axs[2].hist(df['Z'], bins=30, color='yellow', edgecolor='black')
axs[2].plot(df['DateTime'], df['Z'],color='y',label='Z')
axs[2].legend(loc='upper right')
axs[2].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[2].set_xlim(min(df['DateTime']), max(df['DateTime']))
axs[2].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[2].set_ylabel("Z[nT]")
axs[2].grid(True)
plt.minorticks_on()

# axs[3].hist(df['F'], bins=30, color='skyblue', edgecolor='black')
axs[3].plot(df['DateTime'], df['F'], label = 'F')
axs[3].legend(loc='upper right')
axs[3].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[3].set_xlim(min(df['DateTime']), max(df['DateTime']))
axs[3].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[3].set_ylabel("F[nT]")
axs[3].grid(True)
plt.minorticks_on()
# plt.scatter(df['H'].index, df['H'])
plt.show()