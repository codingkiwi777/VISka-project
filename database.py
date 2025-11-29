import sqlite3
from datetime import datetime

class Database:
    """
    SINGLETON PATTERN - Zajišťuje, že existuje pouze jedna instance databáze
    """
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        """Singleton - vytvoří pouze jednu instanci"""
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            print("✅ Singleton: Vytvořena nová instance databáze")
        else:
            print("♻️ Singleton: Použita existující instance databáze")
        return cls._instance
    def __init__(self, db_name='feedback_system.db'):
        self.db_name = db_name
    
    def get_connection(self):
        """Vytvoří připojení k databázi"""
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row  # Umožní přístup k sloupcům jako k dictionary
        return conn
    
    def init_database(self):
        """Vytvoří tabulky v databázi"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabulka restaurací
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS restaurants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                is_golden_star BOOLEAN DEFAULT 0,
                average_rating REAL DEFAULT 0.0,
                total_ratings INTEGER DEFAULT 0
            )
        ''')
        
        # Tabulka kurýrů
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS couriers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                average_rating REAL DEFAULT 0.0,
                total_ratings INTEGER DEFAULT 0
            )
        ''')
        
        # Tabulka hodnocení
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ratings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                restaurant_id INTEGER,
                courier_id INTEGER,
                restaurant_rating INTEGER,
                courier_rating INTEGER,
                food_temperature INTEGER,
                food_freshness INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (restaurant_id) REFERENCES restaurants(id),
                FOREIGN KEY (courier_id) REFERENCES couriers(id)
            )
        ''')
        
        conn.commit()
        conn.close()
        print("✅ Databáze inicializována")
    
    def seed_data(self):
        """Naplní databázi testovacími daty"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Vložení testovacích restaurací
        restaurants = [
            ('Pizza House', 0, 0.0, 0),
            ('Burger King', 0, 0.0, 0),
            ('Sushi Bar', 0, 0.0, 0),
            ('Pasta Italia', 0, 0.0, 0),
            ('Kebab Express', 0, 0.0, 0)
        ]
        cursor.executemany(
            'INSERT INTO restaurants (name, is_golden_star, average_rating, total_ratings) VALUES (?, ?, ?, ?)',
            restaurants
        )
        
        # Vložení testovacích kurýrů
        couriers = [
            ('Jan Novák', 0.0, 0),
            ('Petr Svoboda', 0.0, 0),
            ('Marie Dvořáková', 0.0, 0),
            ('Tomáš Černý', 0.0, 0)
        ]
        cursor.executemany(
            'INSERT INTO couriers (name, average_rating, total_ratings) VALUES (?, ?, ?)',
            couriers
        )
        
        conn.commit()
        conn.close()
        print("✅ Testovací data vložena")
    
    # === RESTAURACE ===
    def get_all_restaurants(self):
        """Vrátí všechny restaurace"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM restaurants ORDER BY average_rating DESC')
        restaurants = cursor.fetchall()
        conn.close()
        return restaurants
    
    def get_restaurant(self, restaurant_id):
        """Vrátí jednu restauraci podle ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM restaurants WHERE id = ?', (restaurant_id,))
        restaurant = cursor.fetchone()
        conn.close()
        return restaurant
    
    def update_restaurant_rating(self, restaurant_id, new_rating):
        """Aktualizuje průměrné hodnocení restaurace"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Získej aktuální data
        cursor.execute('SELECT average_rating, total_ratings FROM restaurants WHERE id = ?', (restaurant_id,))
        row = cursor.fetchone()
        current_avg = row['average_rating']
        current_total = row['total_ratings']
        
        # Vypočítej nový průměr
        new_total = current_total + 1
        new_avg = ((current_avg * current_total) + new_rating) / new_total
        
        # Aktualizuj databázi
        cursor.execute(
            'UPDATE restaurants SET average_rating = ?, total_ratings = ? WHERE id = ?',
            (new_avg, new_total, restaurant_id)
        )
        
        conn.commit()
        conn.close()
    
    def set_golden_star(self, restaurant_id):
        """Nastaví golden star pro restauraci (zruší u ostatních)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Nejdřív zruš golden star u všech
        cursor.execute('UPDATE restaurants SET is_golden_star = 0')
        
        # Pak nastav pro vybranou restauraci
        cursor.execute('UPDATE restaurants SET is_golden_star = 1 WHERE id = ?', (restaurant_id,))
        
        conn.commit()
        conn.close()
    
    # === KURÝŘI ===
    def get_all_couriers(self):
        """Vrátí všechny kurýry"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM couriers ORDER BY average_rating DESC')
        couriers = cursor.fetchall()
        conn.close()
        return couriers
    
    def get_courier(self, courier_id):
        """Vrátí jednoho kurýra podle ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM couriers WHERE id = ?', (courier_id,))
        courier = cursor.fetchone()
        conn.close()
        return courier
    
    def update_courier_rating(self, courier_id, new_rating):
        """Aktualizuje průměrné hodnocení kurýra"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Získej aktuální data
        cursor.execute('SELECT average_rating, total_ratings FROM couriers WHERE id = ?', (courier_id,))
        row = cursor.fetchone()
        current_avg = row['average_rating']
        current_total = row['total_ratings']
        
        # Vypočítej nový průměr
        new_total = current_total + 1
        new_avg = ((current_avg * current_total) + new_rating) / new_total
        
        # Aktualizuj databázi
        cursor.execute(
            'UPDATE couriers SET average_rating = ?, total_ratings = ? WHERE id = ?',
            (new_avg, new_total, courier_id)
        )
        
        conn.commit()
        conn.close()
    
    # === HODNOCENÍ ===
    def add_rating(self, restaurant_id, courier_id, restaurant_rating, courier_rating, food_temp, food_fresh):
        """Přidá nové hodnocení do databáze"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO ratings (restaurant_id, courier_id, restaurant_rating, courier_rating, food_temperature, food_freshness)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (restaurant_id, courier_id, restaurant_rating, courier_rating, food_temp, food_fresh))
        
        conn.commit()
        conn.close()
    
    def get_all_ratings(self):
        """Vrátí všechna hodnocení"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, 
                   rest.name as restaurant_name,
                   c.name as courier_name
            FROM ratings r
            LEFT JOIN restaurants rest ON r.restaurant_id = rest.id
            LEFT JOIN couriers c ON r.courier_id = c.id
            ORDER BY r.created_at DESC
        ''')
        ratings = cursor.fetchall()
        conn.close()
        return ratings
    
    # === STATISTIKY ===
    def get_top_3_restaurants(self):
        """Vrátí TOP 3 restaurace podle hodnocení"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM restaurants 
            WHERE total_ratings > 0
            ORDER BY average_rating DESC 
            LIMIT 3
        ''')
        top_3 = cursor.fetchall()
        conn.close()
        return top_3
    
    def get_statistics(self):
        """Vrátí celkové statistiky systému"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) as total FROM ratings')
        total_ratings = cursor.fetchone()['total']
        
        cursor.execute('SELECT COUNT(*) as total FROM restaurants')
        total_restaurants = cursor.fetchone()['total']
        
        cursor.execute('SELECT COUNT(*) as total FROM couriers')
        total_couriers = cursor.fetchone()['total']
        
        conn.close()
        
        return {
            'total_ratings': total_ratings,
            'total_restaurants': total_restaurants,
            'total_couriers': total_couriers
        }
    
    # === ADMIN OPERACE ===
    def add_restaurant(self, name):
        """Přidá novou restauraci"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO restaurants (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
    
    def delete_restaurant(self, restaurant_id):
        """Smaže restauraci"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM restaurants WHERE id = ?', (restaurant_id,))
        conn.commit()
        conn.close()
    
    def add_courier(self, name):
        """Přidá nového kurýra"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO couriers (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
    
    def delete_courier(self, courier_id):
        """Smaže kurýra"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM couriers WHERE id = ?', (courier_id,))
        conn.commit()
        conn.close()
