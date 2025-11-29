# 📚 NÁVRHOVÉ VZORY V PROJEKTU

Tento dokument vysvětluje všechny návrhové vzory použité v projektu.

---

## 1️⃣ DOMAIN MODEL PATTERN

**Soubor:** `models.py`

**Co to je:**
- Každá třída reprezentuje business entitu (Restaurace, Kurýr, Hodnocení)
- Zapouzdřuje data a chování objektu

**Kde je použit:**
```python
class Restaurant:
    def __init__(self, id, name, is_golden_star, average_rating, total_ratings):
        self.id = id
        self.name = name
        # ... další atributy
```

**Proč:**
- Odděluje business logiku od databáze
- Objekt reprezentuje reálnou entitu z domény

---

## 2️⃣ IDENTITY FIELD PATTERN

**Soubor:** `models.py`

**Co to je:**
- Každý objekt má unikátní identifikátor (ID)
- Umožňuje jednoznačně identifikovat objekty v databázi

**Kde je použit:**
```python
class Restaurant:
    def __init__(self, id, ...):
        self.id = id  # IDENTITY FIELD - unikátní identifikátor

class Courier:
    def __init__(self, id, ...):
        self.id = id  # IDENTITY FIELD - unikátní identifikátor

class Rating:
    def __init__(self, restaurant_id, courier_id, ...):
        self.restaurant_id = restaurant_id  # Reference na restauraci
        self.courier_id = courier_id  # Reference na kurýra
```

**Proč:**
- Umožňuje propojení objektů (Foreign Key)
- Jednoznačná identifikace záznamu v databázi

---

## 3️⃣ SINGLETON PATTERN

**Soubor:** `database.py`

**Co to je:**
- Zajišťuje, že existuje pouze jedna instance třídy
- Globální přístupový bod k této instanci

**Kde je použit:**
```python
class Database:
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            print("✅ Singleton: Vytvořena nová instance databáze")
        else:
            print("♻️ Singleton: Použita existující instance databáze")
        return cls._instance
```

**Proč:**
- Jen jedno databázové připojení v celé aplikaci
- Úspora zdrojů
- Konzistentní přístup k datům

**Jak to vidět:**
Když spustíš aplikaci, v terminálu uvidíš:
```
✅ Singleton: Vytvořena nová instance databáze
♻️ Singleton: Použita existující instance databáze
♻️ Singleton: Použita existující instance databáze
```

---

## 4️⃣ STRATEGY PATTERN

**Soubor:** `rating_strategy.py`

**Co to je:**
- Definuje rodinu algoritmů (různé strategie validace)
- Umožňuje měnit algoritmus za běhu

**Kde je použit:**
```python
class StarRatingStrategy:
    """Strategie pro hvězdičkové hodnocení 1-5"""
    
    def is_valid(self, rating):
        # Validace, zda je hodnocení 1-5
        return 1 <= rating <= 5
```

**Použití v kódu (app.py):**
```python
# STRATEGY PATTERN - Validuj hodnocení
strategy = StarRatingStrategy()
if not strategy.is_valid(restaurant_rating):
    # Chyba - hodnocení není v rozsahu 1-5
```

**Proč:**
- Odděluje algoritmus validace od aplikační logiky
- Snadné přidání nové strategie (např. procenta místo hvězdiček)

---

## 5️⃣ OBSERVER PATTERN

**Soubor:** `rating_observer.py`

**Co to je:**
- Observer sleduje změny v objektu (Subject)
- Když se něco změní, observer je automaticky notifikován

**Kde je použit:**
```python
class RatingObserver:
    """Observer sleduje nová hodnocení"""
    
    def on_rating_added(self, restaurant_id, courier_id, ...):
        # Automaticky přepočítá průměry
        self.database.update_restaurant_rating(...)
        self.database.update_courier_rating(...)

class RatingService:
    """Service s Observerem"""
    
    def add_rating(self, ...):
        self.database.add_rating(...)  # Ulož do DB
        self.observer.on_rating_added(...)  # Notifikuj observer
```

**Použití v kódu (app.py):**
```python
# OBSERVER PATTERN - Automaticky aktualizuje průměry
rating_service.add_rating(
    restaurant_id, courier_id, restaurant_rating, ...
)
# ⬆️ Toto automaticky zavolá observer, který přepočítá průměry!
```

**Proč:**
- Automatické aktualizace bez manuálního volání
- Oddělení logiky (ukládání vs. přepočítávání)

**Jak to vidět:**
Když přidáš hodnocení, v terminálu uvidíš:
```
📢 Observer: Nové hodnocení přidáno
  ✓ Restaurace #1 aktualizována
  ✓ Kurýr #2 aktualizován
✅ Observer: Statistiky aktualizovány
```
