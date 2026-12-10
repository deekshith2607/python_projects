from argparse import ArgumentParser
import json
from datetime import datetime, timedelta
from urllib.parse import urlencode
from urllib.request import urlopen
from rich import print
from rich.console import Console
from rich.table import Table


console = Console()

parser = ArgumentParser(
    prog="Wheather app",
    description="It featches the wheather and returns based on the city name"
)

parser.add_argument('--city',help="Enter the city name")
args = parser.parse_args()


print(f"Name : {args.city}")

def chech_wheather(city):
    data = cache_check(city)

# def ge_code(city):
#     try:
#         code= urlopen(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json")
#         data =  json.loads(code.read().decode())
#         lat = data["results"][0]["latitude"]
#         lon = data["results"][0]["longitude"]
#         return [lat, lon] # 12.97194 77.59369
#     except Exception:
#         raise ConnectionRefusedError("Geo code coundn't be feached")


def setWheather(city,res):
    try:
        data = {
            "observation_time":res[0]["observation_time"],
            "FeelsLikeC":res[0]["FeelsLikeC"],
            "humidity":res[0]["humidity"],
            "temp_C":res[0]["temp_C"],
            "time" : datetime.now().strftime("%H:%M:%S")
        }
        
        with open("chace.json") as f:
            exixting_data = json.load(f)
            exixting_data[city] = data

        with open("chace.json", 'w') as f:
            json.dump(exixting_data, f, indent=2)

    except (FileNotFoundError, json.JSONDecodeError):
        data = {} 
        print("something went wrong while wheather updateing ")  


def fetch_wheather(city):  
    try:  
        res = urlopen(f"https://wttr.in/{city}?format=j1")
        res =  json.loads(res.read().decode())
        setWheather(city,res["current_condition"])
        return res["current_condition"]
    except Exception:
        raise ConnectionError("weather feting unsccessful. :(")

def  show_Table(data):
    table = Table(title="Weather Summary")
    table.add_column("Date", style="green")
    table.add_column("Tem °C", justify="right", style="green")
    table.add_column("Humidity °C", justify="right", style="green")
    table.add_column("Feels Like", justify="right", style="green")

    table.add_row(data["time"], data["temp_C"], data["humidity"], data["FeelsLikeC"])
    console.print(table)


def get_wheather(city):
    
    try:
        with open('chace.json') as file:
            data =  json.load(file)
            show_Table(data[city]);
    except Exception as e:
        print(f"error while featching file from the file")


def cache_check(city):
    try:
        with open('chace.json') as file:
            data =  json.load(file)
        if city in data:
            stored_time = datetime.strptime(data[city]["time"], "%H:%M:%S")
            # strptime gives today's date + stored time, so comparison works
            if datetime.now() - stored_time < timedelta(hours=1):
                return data[city]
            else:
                del data[city]
                with open('chace.json', 'w') as f:
                    json.dump(data, f, indent=2)
    except Exception as e:
        
        print("no data available")
        print(e)
    

# chech_wheather("manglore")

def main(city):
    try:
       data = chech_wheather(city)
       if data :
           print(data)
       else:
           console = Console()
           console.print("Hello", style="bold magenta")
           console.rule("Weather Report")
           with console.status("Fetching weather..."):
              wheather =  fetch_wheather(city)  
           get_wheather(city);

           

    except Exception as a:
        print(a)

main("hyderabad")


