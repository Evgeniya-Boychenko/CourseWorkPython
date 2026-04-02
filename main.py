import json
import os
from pprint import pprint

import requests
from dotenv import load_dotenv

load_dotenv()

def get_geo(ip):
    """Получает гео-данные по IP через сервис ipinfo.io"""
    url = f'https://ipinfo.io/{ip}/geo'
    print(f'Запрос: {url}')

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        result = {
            'ip': data.get('ip'),
            'city': data.get('city', 'Unknown'),
            'region': data.get('region', 'Unknown'),
            'country': data.get('country', 'Unknown'),
            'loc': data.get('loc', 'Unknown'),
            'timezone': data.get('timezone', 'Unknown'),
            'org': data.get('org', 'Unknown')
        }

        return result
    else:
        print(f"Ошибка {response.status_code}: {response.text}")
        return None

def upload_to_yandex(file_path):
    """Загружает файл на Яндекс диск"""
    yandex_token = os.getenv('YANDEX_TOKEN')

    if not yandex_token:
        print("Токен не найден! Проверьте файл .env")
    else:
        headers = {'Authorization': f'OAuth {yandex_token}'}
        remote_path = 'app:/CourseWork/geo_data.json'

        url_get_upload = 'https://cloud-api.yandex.net/v1/disk/resources/upload'
        params = {'path': remote_path, 'overwrite': 'true'}

        response = requests.get(url_get_upload, params=params, headers=headers)

        if response.status_code == 200:
            upload_url = response.json().get('href')
            print("Ссылка для загрузки получена")

            with open(file_path, 'rb') as file:
                files = {'file': file}
                upload_response = requests.post(upload_url, files=files)

            if upload_response.status_code in [200, 201]:
                print("Файл загружен на Яндекс.Диск!")
            else:
                print(f"Ошибка загрузки: {upload_response.status_code}")
                print(upload_response.text)
        else:
            print(f"Ошибка получения ссылки: {response.status_code}")
            print(response.text)

if __name__ == '__main__':
    ip = '89.19.215.248'

    result = get_geo(ip)

    if result:
        print("Итоговые данные:")
        pprint(result)

        with open('geo_data.json', 'w', encoding='utf-8') as file:
            json.dump(result, file, ensure_ascii=False, indent=4)
        print("Данные сохранены в файл 'geo_data.json'")
        upload_to_yandex('geo_data.json')
    else:
        print("Не удалось получить геоданные")
