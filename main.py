from fastapi import FastAPI
from utils import json_to_list_dict
import os 
from typing import Optional


script_dir = os.path.dirname(os.path.abspath(__file__))

path_to_json = os.path.join(script_dir, 'cars.json')



app = FastAPI()

@app.get("/cars")
def get_all_cars():
    return json_to_list_dict(path_to_json)

@app.get("/cars/{id}")
def get_cars_id(id: int):
    cars = json_to_list_dict(path_to_json)
    return_cars = []
    for car in cars:
        if car["cars_id"] == id:
            return_cars.append(car)
    return return_cars

@app.get("/cars/number/{number}")
def get_cars_number(number: str):
    cars = json_to_list_dict(path_to_json)
    return_cars = []
    for car in cars:
        if car["number"] == number:
            return_cars.append(car)
    return return_cars

@app.get("/cars/engine/volume")
def get_cars_engine():
    cars = json_to_list_dict(path_to_json)
    return_cars = []
    for car in cars:
        if car["engine"] > 2.0:
            return_cars.append(car)
    return return_cars

@app.get("/cars/brand/{brand}")
def get_cars_brand(brand: str):
    cars = json_to_list_dict(path_to_json)
    return_cars = []
    for car in cars:
        if car["name"] == brand:
            return_cars.append(car)
    return return_cars

@app.get("/cars/year/{year_from}/{year_to}")
def get_cars_year(year_from: int, year_to: int):
    return {
        "message": "В текущей версии данных нет информации о годе выпуска автомобилей",
        "available_cars": len(json_to_list_dict(path_to_json))
    }