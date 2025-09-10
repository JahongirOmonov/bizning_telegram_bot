import requests
from pprint import pprint
url = 'https://v6.exchangerate-api.com/v6/4349ab33d20d7bcd8b3d14da/pair/USD/UZS/22'
response = requests.get(url)
data = response.json()
pprint(data)



# from datetime import datetime
# vaqt = str(datetime.now())
# vaqt_clice = vaqt[:19]


