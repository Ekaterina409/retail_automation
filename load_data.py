
import csv
import os
import glob
import re
import sqlite3
from datetime import datetime
from config import DATA_DIR, DB_PATH

if datetime.now().weekday() == 6:
    print("Сегодня воскресенье. Загрузка пропущена.")
    exit()

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Автоматически создаём таблицу, если её нет
with open(os.path.join('sql', 'create_tables.sql'), 'r', encoding='utf-8') as f:
    cursor.executescript(f.read())

csv_pattern = os.path.join(DATA_DIR, "*_*.csv")
files = glob.glob(csv_pattern)
valid_name = re.compile(r"^(\d+)_(\d+)\.csv$")

for filepath in files:
    basename = os.path.basename(filepath)
    match = valid_name.match(basename)
    
    if not match:
        print(f" Пропускаем {basename} (неверный формат)")
        continue

    shop_num = int(match.group(1))
    cash_num = int(match.group(2))
    print(f" Загружаю: {basename}")

    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute("""
                INSERT INTO sales (doc_id, shop_num, cash_num, item, category, amount, price, discount, load_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row['doc_id'], shop_num, cash_num, row['item'], row['category'],
                int(row['amount']), float(row['price']), float(row['discount']),
                datetime.now().strftime('%Y-%m-%d')
            ))

conn.commit()
conn.close()
print("Загрузка завершена!")