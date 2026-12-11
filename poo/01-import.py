import requests


response = requests.get('https://api.github.com')

if response.status_code == 200:
    print(response.json())


response = requests.get('https://courses.boxydev.com/python', auth=('boxy', 'boxyboxy'))

print(response.status_code)
if response.status_code == 200:
    print(response.text)
