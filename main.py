from config import API_ID, API_KEY
import requests

nutrition_end_point = "https://app.100daysofpython.dev"
sheety_end_point = "https://api.sheety.co/b9a529c4f6fefdbe9458756c6378705d/workoutProject/workouts"
headers = {
    "x-app-id": API_ID,
    "x-app-key": API_KEY
}

query_data = {
    "query": "ran 3 kilometer",
    "gender": "male"
}

nutrition_response = requests.post(url=f"{nutrition_end_point}/v1/nutrition/natural/exercise", json=query_data, headers=headers)
print(nutrition_response.text)

sheety_response = requests.post(url=sheety_end_point, json= nutrition_response)
print(sheety_response.text)









