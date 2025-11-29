# 🍔 Feedback Systém pro Objednávky Jídel

# Flask = Python webový framework (knihovna pro tvorbu webových aplikací) pro routování a renderování HTML
 
Co Flask dělá:
🌐 Vytváří webový server (běží na http://127.0.0.1:5000)
🛣️ Routování - mapuje URL na funkce (např. /customer → funkce customer_menu())
📄 Renderování HTML - spojuje Python data s HTML šablonami
🔄 Zpracování formulářů - přijímá POST requesty z formulářů

## 🚀 Jak to spustit

### 1. Nainstaluj závislosti

```bash
pip install -r requirements.txt
```

Nebo pokud máš Python 3:
```bash
pip3 install -r requirements.txt
```

### 2. Spusť aplikaci

```bash
python app.py
```

Nebo:
```bash
python3 app.py
```

### 3. Otevři v prohlížeči

```
http://127.0.0.1:5000
```

## 📁 Struktura projektu

```
project/
│
├── app.py                 # Hlavní Flask aplikace
├── database.py            # Databázová vrstva (SQLite)
├── models.py              # Domain Model třídy
├── requirements.txt       # Python závislosti
├── README.md              # Tento soubor
│
├── templates/             # HTML šablony
│   ├── index.html         # Hlavní menu
│   ├── customer_menu.html # Menu pro zákazníka
│   └── admin_menu.html    # Menu pro admina
│
└── feedback_system.db     # SQLite databáze (vytvoří se automaticky)
```

## 💾 Databáze
- Používá se **SQLite** - databáze v jednom souboru
- Automaticky se vytvoří při prvním spuštění

### 🎨 Funkce:
- **Hodnocení systém** - kompletní formulář
- **Golden Star** - označení oblíbené restaurace
- **TOP 3 restaurace** - podium s medailemi
- **Admin správa** - přidávání/mazání restaurací a kurýrů
- **Flash messages** - notifikace o úspěchu/chybě

### 🏗️ Návrhové vzory (5 celkem):
1. **Domain Model** - `models.py` - třídy Restaurant, Courier, Rating
2. **Identity Field** - `models.py` - unikátní ID v každém objektu
3. **Singleton** - `database.py` - pouze jedna instance databáze
4. **Strategy** - `rating_strategy.py` - validace hodnocení 1-5
5. **Observer** - `rating_observer.py` - automatické přepočítávání průměrů

### 📚 Dokumentace:
- **NAVRHOVE_VZORY.md** - detailní vysvětlení každého vzoru
- **README.md** - návod na spuštění
- **Komentáře v kódu** - každý vzor je označen

## 🛠️ Poznámky

- Port: 5000 (pokud je obsazený, změň v `app.py`)
- Debug mode: Zapnutý (změny v kódu se projeví po refreshi)
- Databáze: SQLite (soubor `feedback_system.db`)
