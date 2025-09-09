import datetime

today = datetime.date.today()
new_year = datetime.date(today.year + 1,1,1)
print("До Нового года осталось: " + str((new_year-today).days) + " дней")