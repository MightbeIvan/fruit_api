import requests
import json

def get_fruit_info(fruit):
        #  Teh Endpoint
        endpoint =url = f"http://www.fruityvice.com/api/fruit/{fruit}"

        #  Make a request in our code  and  store the response.
        response = requests.get(endpoint)

        # print(response.text)
        fruit_data = response.json()

        # print(json.dumps (fruit_data, indent =4 ))

        # Grab the name:

        name = (fruit_data ["name"])
        calories = fruit_data ["nutritions"]["calories"]
        family = fruit_data ["family"]

        print(f"{name} has {calories} calories.")
        print(f"{name} is in the {family} family.")

get_fruit_info("banana")