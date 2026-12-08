from argparse import ArgumentParser
import json
from datetime import datetime, timedelta
from urllib.parse import urlencode
from urllib.request import urlopen


parser = ArgumentParser(
    prog="Wheather app",
    description="It featches the wheather and returns based on the city name"
)

parser.add_argument('--city',help="Enter the city name")
args = parser.parse_args()


print(f"Name : {args.city}")

def chech_wheather(city):
    data = cache_check(city)

def ge_code(city):
    code= urlopen(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json")
    data =  json.loads(code.read().decode())
    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]
    print(lat, lon)  # 12.97194 77.59369

ge_code("bengaluru")

def fetch_wheather(city):
    ""


def cache_check(city):
    try:
        with open('chace.json','r') as file:
            data =  json.load(file)
        now = datetime.now()
        if city in file and data.time -  now.strftime("%H:%M:%S") < timedelta(hours=1):
            return data
    except Exception as e:
        return []
    


