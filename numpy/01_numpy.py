# import shri_library as sl
# print(sl.add(1,2))

# import shri_library as sl
# print(sl.square(3))

# import shri_library as sl
# print(sl.squareroot(9))

import pandas as pd
import numpy as np
path="C:/Users/HP/Desktop/Shriraj/numpy/abg20260501vmin.MIN"
df = pd.read_csv(path,skiprows=21,header=None,sep=r'\s+')
print(df)

df.columns = ["Date","time","julian day","H","D","Z","F"]
print(df)
# print(np.diff(df['H']))

# max_h= np.max(df['H'])
# print(max_h)

# min_h= np.min(df['H'])
# print(min_h)

# amp_h= max_h - min_h
# print(amp_h)

# max_f= np.max(df['F'])
# print(max_f)

# min_f= np.min(df['F'])
# print(min_f)

# amp_f= max_f - min_f
# print(amp_f)

# print(df['H'])
# print(df['H'] + 200)

# df1= df[["H","D","Z","F"]] +200
# print(df1)

# df1= df[["H","D","Z","F"]] -200
# print(df1)

# class AlilbagPython:
#     def __init__(self,name,age,gender):
#         self.name = name
#         self.age = age
#         self.gender = gender

#     def show_info(self):
#         print(self.name)
#         print(self.age)
#         print(self.gender)

# student1 = AlilbagPython("Subhan", 21, "male")
# student1.show_info()

# print(student1.name)

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df['DateTime'] = df['Date'] + ':' + df['time']


df = df [["DateTime", 'H', 'D','Z','F']]
print(df)

df['DateTime'] = pd.to_datetime(df['DateTime'] , format= '%Y-%m-%d:%H:%M:%S.%f')
# print(df['DateTime'] )


# fig.title("Geomagnetic Data")

fig, axs = plt.subplots(4, 1)
plt.suptitle('Geomag Data')


axs[0].plot(df['DateTime'], df['H'], label='H')
axs[0].legend(loc='upper right')
axs[0].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[0].set_xlim(min(df['DateTime']), max(df['DateTime']))
# axs[0].xlabel("X-Axis Label")  # Sets the x-axis label
axs[0].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[0].set_ylabel("H[nT]")
plt.grid(which='major')
# plt.grid(True)





axs[1].plot(df['DateTime'], df['D'],label='D')
axs[1].legend(loc='upper right')
axs[1].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[1].set_xlim(min(df['DateTime']), max(df['DateTime']))
axs[1].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[1].set_ylabel("D[nT]")
# plt.grid(True)
plt.grid(which='major')

axs[2].plot(df['DateTime'], df['Z'],label='Z')
axs[2].legend(loc='upper right')
axs[2].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[2].set_xlim(min(df['DateTime']), max(df['DateTime']))
axs[2].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[2].set_ylabel("Z[nT]")
plt.grid(True)
plt.minorticks_on()


axs[3].plot(df['DateTime'], df['F'], label = 'F')
axs[3].legend(loc='upper right')
axs[3].xaxis.set_major_formatter(mdates.DateFormatter('%H'))
axs[3].set_xlim(min(df['DateTime']), max(df['DateTime']))
axs[3].set_xlabel("Time In Minute for 24 Hourse")  # Sets the x-axis label for this specific Axes
axs[3].set_ylabel("F[nT]")
plt.grid(True)
plt.minorticks_on()
# # plt.scatter(df['H'].index, df['H'])
plt.show()


