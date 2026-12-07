import requests
from bs4 import BeautifulSoup
import csv

# --- НАСТРОЙКИ ---
# Пока используем тестовый сайт, чтобы проверить работу
URL = "https://example.com" 
OUTPUT_FILE = "prices.csv"

def parse():
    print(f"Парсим: {URL}")
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(URL, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Для примера просто берем заголовок страницы
        title = soup.title.string if soup.title else "Нет заголовка"
        
        with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Данные"])
            writer.writerow([title])
            
        print(f"Готово! Сохранено в {OUTPUT_FILE}")
        
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    parse()