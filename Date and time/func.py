import datetime as dt
d=dt.datetime.now()
print('date =',d)

import datetime as dt
d=dt.datetime.now()
cdate=d.date()
print('date =',cdate)
ctime=d.time()
print('ctime =',ctime)

import datetime as dt
# current dateTime
d = dt.datetime.now()
print("current date time =",d)

# convert to date String
date = d.strftime("%d/%m/%Y")
print('Date String :', date)

# convert to time String
time = d.strftime("%H:%M:%S")
print('Time String :', time)

# year
year = d.strftime("%Y")
print('Year String :', year)

# Month
month = d.strftime("%m")
print('Month String :', month)

# Day
day = d.strftime("%d")
print('Day String :', day)

import datetime as dt
x_time = dt.datetime.now()
print('Current Time:', x_time)
print("Time in 24 hours format :", x_time.strftime("%H-%M-%S"))
print("Time in 12 hours format :", x_time.strftime("%I-%M-%S"))   