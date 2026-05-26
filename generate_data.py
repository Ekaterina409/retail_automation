
import csv
import os
import random
from datetime import datetime
from config import DATA_DIR, NUM_SHOPS, CASHES_PER_SHOP

if datetime.now().weekday() == 6:
    print(" Сегодня воскресенье. Генерация пропущена.")
    exit()

ITEMS = {
    'Бытовая химия': ['Средство для посуды', 'Стиральный порошок', 'Гель для стирки'],
    'Текстиль': ['Полотенце', 'Скатерть', 'Фартук'],
    'Посуда': ['Кастрюля 3л', 'Сковорода', 'Тарелка'],
    'Хозтовары': ['Губка', 'Мешки для мусора', 'Перчатки']
}

os.makedirs(DATA_DIR, exist_ok=True)

for shop in range(1, NUM_SHOPS + 1):
    for cash in range(1, CASHES_PER_SHOP + 1):
        filename = f"{shop}_{cash}.csv"
        filepath = os.path.join(DATA_DIR, filename)

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['doc_id', 'item', 'category', 'amount', 'price', 'discount'])

            for _ in range(random.randint(3, 5)):
                doc_id = f"CHK{random.randint(10000, 99999)}"
                for _ in range(random.randint(1, 3)):
                    category = random.choice(list(ITEMS.keys()))
                    item = random.choice(ITEMS[category])
                    amount = random.randint(1, 5)
                    price = round(random.uniform(50, 500), 2)
                    discount = round(random.uniform(0, price * 0.3), 2) if random.random() > 0.5 else 0.0
                    writer.writerow([doc_id, item, category, amount, price, discount])
        print(f"✅ Создан: {filepath}")