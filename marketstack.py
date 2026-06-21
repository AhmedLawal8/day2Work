import requests
import os

BASE_URL = "http://api.marketstack.com/v1/"
access_key = os.environ.get('MARKETSTACK_ACCESS_KEY')
ticker = input('Enter a stock ticker to get info from: ')
r = requests.get(BASE_URL + "eod?access_key=" + access_key + "&symbols=" + ticker)

print(r.status_code)
print(r.text)