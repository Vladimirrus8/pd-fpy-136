import requests
import json
import os


# Функция для загрузки изображения
def upload_to_yandex_disk(token, file_path, file_name):
    # URL для загрузки файла на Яндекс Диск
    upload_url = 'https://cloud-api.yandex.net/v1/disk/resources/upload'
    headers = {'Authorization': token}

    # Получаем ссылку для загрузки файла
    params = {'path': f'pd-fpy-136/{file_name}', 'overwrite': 'true'}
    response = requests.get(upload_url, headers=headers, params=params)

    if response.status_code != 200:
        print("Error getting upload URL:", response.content)
        return False

    upload_link = response.json()['href']

    # Загружаем файл по полученной ссылке
    with open(file_path, 'rb') as file:
        upload_response = requests.put(upload_link, files={'file': file})

    return upload_response.status_code == 201  # 201 означает, что файл успешно загружен


# Основная функция
def main():
    # Ввод данных пользователем
    cat_text = input("Введите текст для картинки: ")
    yandex_token = input("Введите токен с Полигона Яндекс.Диска: ")

    # Получаем картинку с сайта cataas.com
    image_url = f'https://cataas.com/cat/cute/says/{cat_text}'
    image_response = requests.get(image_url)

    if image_response.status_code != 200:
        print("Error fetching image:", image_response.content)
        return

    # Сохраняем картинку локально
    file_name = f"{cat_text}.jpg"
    file_path = os.path.join(os.getcwd(), file_name)
    with open(file_path, 'wb') as img_file:
        img_file.write(image_response.content)

    # Загружаем картинку на Яндекс.Диск
    if upload_to_yandex_disk(yandex_token, file_path, file_name):
        print(f"Файл '{file_name}' успешно загружен на Яндекс Диск.")
    else:
        print("Ошибка при загрузке файла на Яндекс Диск.")

    # Создаем JSON-файл с информацией
    file_info = {
        "file_name": file_name,
        "file_size": len(image_response.content)
    }

    with open('file_info.json', 'w') as json_file:
        json.dump(file_info, json_file, indent=4)

    print("Информация о файле сохранена в 'file_info.json'.")


# Запуск программы
if __name__ == "__main__":
    main()