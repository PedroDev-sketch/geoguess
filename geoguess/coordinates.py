import random as rd

def random_coordinate():
    lat = rd.uniform(-90, 90)
    long = rd.uniform(-180, 180)
    return lat, long