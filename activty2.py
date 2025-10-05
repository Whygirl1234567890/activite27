def hotel_cost(night):
    return 140*night

def plane_ride_cost (city):
    if "Charlotte"== city:
        return 183
    if "Tampa" == city:
        return 220
    if "Pittsburgh" == city:
        return 222
    if "Los angeles" == city:
        return 475

def rental_car_cost (days):
    if days >= 7:
        return 40*days - 50
    if days >= 3:
        return 40*days - 20
    else:
        return 40*days
    
def trip_cost(city, days, spending_money):
    return rental_car_cost(days)+ plane_ride_cost(city) + hotel_cost(days) + spending_money

print("cost of car rental", rental_car_cost(5))
print("cost of plane ride", plane_ride_cost("Los angeles"))
print("cost of hotel", hotel_cost(7))
print("total cost of the trip", trip_cost("los angeles", 7, 500))
print(trip_cost("tampa", 6, 500))
