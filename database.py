import sqlite3
import os

DB_PATH = 'cafe.db'

def init_db():
    # Mevcut veritabanı varsa sil (her çalıştırmada temiz başlamak için)
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Tabloyu oluştur
    cursor.execute('''
        CREATE TABLE menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    ''')

    # Başlangıç verilerini ekle
    sample_data = [
        ('Filtre Kahve', 'Kahve', 60.0),
        ('Americano', 'Kahve', 70.0),
        ('Latte', 'Kahve', 80.0),
        ('Cheesecake', 'Tatlı', 120.0),
        ('Tiramisu', 'Tatlı', 130.0)
    ]

    cursor.executemany('INSERT INTO menu (name, category, price) VALUES (?, ?, ?)', sample_data)

    conn.commit()
    conn.close()
    print("Veritabanı başarıyla oluşturuldu ve veriler eklendi.")

def get_menu():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Sütun isimleriyle erişmek için
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM menu')
    rows = cursor.fetchall()
    conn.close()
    
    # Dict listesine çevir
    return [dict(row) for row in rows]

if __name__ == '__main__':
    init_db()
