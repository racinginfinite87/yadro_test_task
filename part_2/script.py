import requests
import logging

# Настройка логирования: выводим в консоль уровень сообщения и текст
logging.basicConfig(level=logging.INFO)

base_url = "https://tools-httpstatus.pickup-services.com"
test_codes = [200, 301, 404, 500, 201]

def process_request(status_code):

    url = f"{base_url}/{status_code}"

    # allow_redirects=False нужен, чтобы перехватить 3xx, не переходя по ссылке
    response = requests.get(url, allow_redirects=False)

    if response.status_code >= 400:
        raise requests.HTTPError(f"{response.status_code} status code received")
    
    else:
        logging.info(f"Status code: {response.status_code}")
        logging.info(f"Body: {response.text.strip()}")


for code in test_codes:

    try:
        process_request(code)

    except requests.RequestException as e:
        logging.error(e)





