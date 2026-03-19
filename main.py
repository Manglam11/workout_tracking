from config import API_ID, API_KEY, SHEETY_TOKEN, SHEETY_END_POINT
import requests
from datetime import datetime

nutrition_end_point = "https://app.100daysofpython.dev"
sheety_end_point = SHEETY_END_POINT
headers = {
    "x-app-id": API_ID,
    "x-app-key": API_KEY
}

query_data = {
    "query": "'walked 3 miles', 'brisk walk 45 min'",
    "gender": "male"
}

# print(datetime.today().strftime("%H:%M:%S"))

nutrition_response = requests.post(url=f"{nutrition_end_point}/v1/nutrition/natural/exercise",
                                   json=query_data,
                                   headers=headers)
nutrition_data = nutrition_response.json()
# print(nutrition_data)
# print(nutrition_data["exercises"][0]["name"])

sheety_header = {
"Authorization": f"Bearer {SHEETY_TOKEN}"
}

sheety_data = {
    "workout": {
        "date": datetime.today().strftime("%d/%m/%Y"),
        "time": datetime.today().strftime("%H:%M:%S"),
        "exercise": nutrition_data["exercises"][0]["name"].title(),
        "duration": nutrition_data["exercises"][0]["duration_min"],
        "calories": nutrition_data["exercises"][0]["nf_calories"],
    }
}

sheety_response = requests.post(url=sheety_end_point, json=sheety_data, headers=sheety_header)
print(sheety_response.status_code)
print(sheety_response.text)

