import requests
from config import PIXELA_TOKEN
from datetime import datetime

pixela_end_point = "https://pixe.la/v1/users"
USERNAME = "manglam"
GRAPH_ID = "graph1"

user_params = {
    "token": PIXELA_TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# response = requests.post(url=pixela_end_point, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_end_point}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Running Graph",
    "unit": "kilometer",
    "type": "float",
    "color": "ajisai",
}

headers = {
    "X-USER-TOKEN": PIXELA_TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers= headers)
# print(response.text)


# current_year = str(datetime.today().year)
# current_month = str(datetime.today().month)
# current_day = str(datetime.today().day)
#
# today_date = current_year+current_month+current_day
# print(today_date)

today_date = datetime.today().strftime("%Y%m%d")

graph_pixel_add_endpoint = f"{pixela_end_point}/{USERNAME}/graphs/{GRAPH_ID}"
pixel_data = {
    "date": today_date,
    "quantity": input("How many kilometers you ran today: "),
    # "optionalData": json.dumps({
    #     "note": "Fast run today, felt energetic"
    # })
}

# response =  requests.post(url=graph_pixel_endpoint, json=pixel_config, headers= headers)
# print(response.text)
graph_pixel_update_endpoint = f"{pixela_end_point}/{USERNAME}/graphs/{GRAPH_ID}/{today_date}"
pixel_update_data = {
    "quantity": "1.5",
}

# response = requests.put(url=graph_pixel_update_endpoint, json=pixel_update_data, headers=headers)
# print(response.text)




response = requests.delete(url=graph_pixel_update_endpoint, headers=headers)
print(response.text)


