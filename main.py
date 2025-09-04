import requests
import os
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()

tdsb_username = os.getenv("TDSB_USERNAME")
tdsb_password = os.getenv("TDSB_PASSWORD")
tdsb_token = os.getenv("ACCESS_TOKEN")
tdsb_school_code = os.getenv("SCHOOL_CODE")

HEADERS = {
    'X-Client-App-Info': 'Android||2024Oct01120000P|False|1.2.6|False|306|False',
    'Content-Type': 'x-www-form-urlencoded',
    'Authorization': f'Bearer {tdsb_token}'
}


def auth_token_gen(username, password):
    URL = "https://zappsmaprd.tdsb.on.ca/token"
    HEADERS = {
        'X-Client-App-Info': 'Android||2024Oct01120000P|False|1.2.6|False|306|False',
        'Content-Type': 'x-www-form-urlencoded',
    }
    data = {
        'username': username,
        'password': password,
        'grant_type': 'password'
    }

    API_RESPONSE = requests.post(url=URL,data=data,headers=HEADERS)
    #print(API_RESPONSE.text)

    access_token = API_RESPONSE.json()["access_token"]

    with open(".env","a") as f:
        f.write(f"ACCESS_TOKEN={access_token}\n")



    print("ACCESS TOKEN FETCH SUCCESSFUL")

def fetch_school_code():

    URL = "https://zappsmaprd.tdsb.on.ca/api/Account/GetUserInfo"

    API_RESPONSE = requests.get(url=URL,headers=HEADERS)

    print(API_RESPONSE.text)



def fetch_timetable():

    #ddmmyyyy format
    date = '03092025'
    URL = f"https://zappsmaprd.tdsb.on.ca/api/TimeTable/GetTimeTable/Student/{tdsb_school_code}/{date}/{date}"

    API_RESPONSE = requests.get(url=URL,headers=HEADERS)

    #print(API_RESPONSE.text)

    data = API_RESPONSE.json()

    for course in data["CourseTable"]:
        class_code = course["StudentCourse"]["ClassCode"]
        class_name = course["StudentCourse"]["ClassName"]
        class_room = course["StudentCourse"]["RoomNo"]

        class_time_start = datetime.fromisoformat(course["StudentCourse"]["EndTime"])
        class_time_start_12hr = class_time_start.strftime("%I:%M %p")

        class_time_end = datetime.fromisoformat(course["StudentCourse"]["EndTime"])
        class_time_end_12hr = class_time_end.strftime("%I:%M %p")

        print(f"{class_code}: {class_name}: Room {class_room}: {class_time_start_12hr} - {class_time_end_12hr}")
        




def main():
    print("Starting")
    #auth_token_gen(tdsb_username,tdsb_password)


fetch_timetable()