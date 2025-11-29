"""
Domain Model - základní třídy pro reprezentaci objektů

NÁVRHOVÉ VZORY použité v tomto souboru:
1. Domain Model Pattern - každá třída reprezentuje business entitu
2. Identity Field Pattern - každý objekt má unikátní ID pro identifikaci v databázi
"""

class Restaurant:
    """
    Třída reprezentující restauraci
    
    IDENTITY FIELD PATTERN: Atribut 'id' slouží jako unikátní identifikátor
    """
    
    def __init__(self, id, name, is_golden_star=False, average_rating=0.0, total_ratings=0):
        self.id = id  # IDENTITY FIELD - unikátní identifikátor
        self.name = name
        self.is_golden_star = is_golden_star
        self.average_rating = average_rating
        self.total_ratings = total_ratings
    
    def __repr__(self):
        star = "⭐" if self.is_golden_star else ""
        return f"Restaurant({self.name} {star} - {self.average_rating:.1f}⭐ ({self.total_ratings} hodnocení))"


class Courier:
    """
    Třída reprezentující kurýra
    
    IDENTITY FIELD PATTERN: Atribut 'id' slouží jako unikátní identifikátor
    """
    
    def __init__(self, id, name, average_rating=0.0, total_ratings=0):
        self.id = id  # IDENTITY FIELD - unikátní identifikátor
        self.name = name
        self.average_rating = average_rating
        self.total_ratings = total_ratings
    
    def __repr__(self):
        return f"Courier({self.name} - {self.average_rating:.1f}⭐ ({self.total_ratings} hodnocení))"


class Rating:
    """
    Třída reprezentující hodnocení
    
    IDENTITY FIELD PATTERN: Propojení přes restaurant_id a courier_id
    """
    
    def __init__(self, restaurant_id, courier_id, restaurant_rating, 
                 courier_rating, food_temperature, food_freshness):
        self.restaurant_id = restaurant_id  # IDENTITY FIELD - reference na restauraci
        self.courier_id = courier_id  # IDENTITY FIELD - reference na kurýra
        self.restaurant_rating = restaurant_rating
        self.courier_rating = courier_rating
        self.food_temperature = food_temperature
        self.food_freshness = food_freshness
    
    def __repr__(self):
        return f"Rating(Restaurant: {self.restaurant_rating}⭐, Courier: {self.courier_rating}⭐)"
