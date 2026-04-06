def hotelcost(nights):
    return 78*nights

def planecost(city):
    if "Manchester" == city:
        return 495
    elif "New York" == city:
        return 612
    elif "Tokyo" == city:
        return 567
    elif "Berlin" == city:
        return 529
    
def rentcarcost(days):
    if days >= 7:
        return 40*days-50
    elif days >= 3:
        return 40*days-20
    else:
        return 40*days

def tripcost(city,days,spending_money):
    return rentcarcost(days)+hotelcost(days)+planecost(city)+spending_money

print("Cost of the car rent: ",rentcarcost(13))
print("Cost of the plane ride: ",planecost("Tokyo"))
print("Cost of the trip: ",tripcost("Tokyo",13,5500))
print(tripcost("Manchester",7,7482))