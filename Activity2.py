import random
import time

def get_random_date(startdate,enddate):
    print("Printing random date between ",startdate," and ",enddate)
    randomgenerator = random.random()
    dateformat = "%m/%d/%Y"

    starttime = time.mktime(time.strptime(startdate,dateformat))
    endtime = time.mktime(time.strptime(enddate,dateformat))

    randomtime = starttime + randomgenerator*(endtime - starttime)
    randomdate = time.strftime(dateformat,time.localtime(randomtime))
    return randomdate

print("Random date = ",get_random_date("4/5/2014","12/27/2018"))