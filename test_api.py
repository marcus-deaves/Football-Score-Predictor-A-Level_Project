import requests
from Private_info import apikey


url = "https://api-football-v1.p.rapidapi.com/v3/players"

querystring = {"team":"49","league":"39","season":"2022"}

headers = {"X-RapidAPI-Key": apikey,
           "X-RapidAPI-Host": "api-football-v1.p.rapidapi.com"}

response = requests.get(url, headers=headers, params=querystring)

test = response.json()

test = [test["response"]][0]

for x in range(len(test)):
    print(test[x]["statistics"][0]["shots"]["total"])