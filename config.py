import os
from dotenv import load_dotenv

load_dotenv()

API_ID = os.getenv("API_ID")
API_KEY = os.getenv("API_KEY")
SHEETY_TOKEN = os.getenv("SHEETY_TOKEN")
SHEETY_END_POINT = os.getenv("SHEETY_END_POINT")