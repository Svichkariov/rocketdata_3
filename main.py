import requests
from bs4 import BeautifulSoup
import json


def one_station_ (all_id):
    url = 'https://lukoil.bg/bg/ForMotorists/PetrolStation'
    params = {'type': 'gasStation',
                'id': all_id
    }

    # Получение HTML
    response = requests.get(url, params=params)
    if response.status_code == 200:
        print(response.status_code)
        soup = BeautifulSoup(response.text, 'html.parser')
    else: print(response.status_code)


    # название, ажресс, телефон, локации
    name = soup.find('div', class_='panel-heading').text.split()
    name_location = ' '.join(name)
    address = soup.find('p', class_='address-gas').text.split()
    address_location = ' '.join(address)
    tel = soup.find('div', class_='list-contacts').text.strip()


    # получение координат
    coord = soup.find('div', class_='route-planner')
    coordinat = coord.find('a')['href']
    coord_ = coordinat.split('Lat=')[1]
    coord1 = coord_.split('&')[0]
    coord__ = coord_.split('Lng=')[1]
    coord2 = coord__.split('&')[0]
    latlon = [coord1,coord2]


    # на сайте есть только изображение, в коде нет точного времени
    work_house = None


    one_station = {'name': name_location,
                    'address': address_location,
                    'latlon': latlon,
                    'phones': [tel],
                    'working_house': [work_house]}

    return one_station

#Не нашел как извлечь с сайта id, взял для примера решения задачи в ручную
all_id = [4990,4967,4822,4986,4987]

all_station = []
for i in all_id:
    rez = one_station_(i)
    all_station.append(rez)


with open('all_station.json', 'w', encoding='utf-8') as file:
    json.dump(all_station, file, ensure_ascii=False, indent=4)
