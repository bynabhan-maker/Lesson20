from datetime import date,time,datetime

today = date.today()
time_now = datetime.now()
print("Today's date is: ",today)
print("The current date and time is: ",time_now)

print("Current year: ",today.year)
print("Current month: ",today.month)
print("Current date: ",today.day)