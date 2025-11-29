"""
STRATEGY PATTERN - Různé strategie pro validaci hodnocení

Tento pattern umožňuje měnit způsob validace podle typu hodnocení.
V našem případě používáme hvězdičkové hodnocení 1-5.
"""

class StarRatingStrategy:
    """
    STRATEGY PATTERN - Strategie pro hvězdičkové hodnocení (1-5)
    
    Validuje, zda je hodnocení v rozsahu 1-5 hvězdiček.
    """
    
    def __init__(self, min_stars=1, max_stars=5):
        self.min_stars = min_stars
        self.max_stars = max_stars
    
    def is_valid(self, rating):
        """Zkontroluje, zda je hodnocení v rozsahu 1-5"""
        if not isinstance(rating, (int, float)):
            return False
        if rating < self.min_stars or rating > self.max_stars:
            return False
        return True
    
    def validate(self, rating):
        """Validuje hodnocení, vyhodí chybu pokud není v rozsahu"""
        if not self.is_valid(rating):
            raise ValueError(f"Hodnocení musí být mezi {self.min_stars} a {self.max_stars}")
        return True
