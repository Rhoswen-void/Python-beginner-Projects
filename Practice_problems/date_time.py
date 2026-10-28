import datetime

date = datetime.date(2025,9,2) #year,month,day
today = datetime.date.today()

time = datetime.time(12,30,0)
now = datetime.datetime.now()
now = now.strftime("%H:%M:%S || %d-%m-%Y")


target_date = datetime.datetime(2026, 9, 20, 12, 30, 1)
current_date = datetime.datetime.now()

print(target_date)

if target_date < current_date:
    print("Target date time has passed.")
else:
    print("Target date has not passed.")