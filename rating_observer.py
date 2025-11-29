"""
OBSERVER PATTERN - Automatické notifikace při změnách hodnocení

Když zákazník přidá nové hodnocení, systém automaticky:
1. Aktualizuje průměr restaurace
2. Aktualizuje průměr kurýra
3. Aktualizuje statistiky
"""

class RatingObserver:
    """
    OBSERVER PATTERN - Observer pro sledování změn v hodnocení
    
    Automaticky reaguje na nová hodnocení a aktualizuje databázi.
    """
    
    def __init__(self, database):
        self.database = database
    
    def on_rating_added(self, restaurant_id, courier_id, restaurant_rating, courier_rating):
        """
        Reaguje na přidání nového hodnocení
        
        Automaticky přepočítá průměry restaurace a kurýra
        """
        print(f"📢 Observer: Nové hodnocení přidáno")
        
        # Aktualizuj průměr restaurace
        self.database.update_restaurant_rating(restaurant_id, restaurant_rating)
        print(f"  ✓ Restaurace #{restaurant_id} aktualizována")
        
        # Aktualizuj průměr kurýra
        self.database.update_courier_rating(courier_id, courier_rating)
        print(f"  ✓ Kurýr #{courier_id} aktualizován")
        
        print("✅ Observer: Statistiky aktualizovány")


class RatingService:
    """
    Service pro správu hodnocení s Observer patternem
    
    Když přidáš hodnocení, automaticky notifikuje observery
    """
    
    def __init__(self, database):
        self.database = database
        self.observer = RatingObserver(database)  # Připoj observer
    
    def add_rating(self, restaurant_id, courier_id, restaurant_rating, 
                   courier_rating, food_temp, food_fresh):
        """
        Přidá hodnocení a automaticky aktualizuje statistiky (Observer pattern)
        """
        # Ulož hodnocení do databáze
        self.database.add_rating(
            restaurant_id, courier_id, restaurant_rating,
            courier_rating, food_temp, food_fresh
        )
        
        # Notifikuj observer - automaticky přepočítá průměry
        self.observer.on_rating_added(
            restaurant_id, courier_id, restaurant_rating, courier_rating
        )
        
        return True
