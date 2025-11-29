from flask import Flask, render_template, request, redirect, url_for, flash
from database import Database
from models import Restaurant, Courier, Rating
from rating_strategy import StarRatingStrategy
from rating_observer import RatingService
import os

app = Flask(__name__)
app.secret_key = 'my-secret-key-anteater'

# SINGLETON PATTERN - Vytvoří pouze jednu instanci databáze
db = Database()

# OBSERVER PATTERN - Service pro automatické přepočítávání statistik
rating_service = RatingService(db)

@app.route('/')
def index():
    """Hlavní menu aplikace"""
    return render_template('index.html')

@app.route('/customer')
def customer_menu():
    """Menu pro zákazníka"""
    restaurants = db.get_all_restaurants()
    couriers = db.get_all_couriers()
    return render_template('customer_menu.html', restaurants=restaurants, couriers=couriers)

@app.route('/admin')
def admin_menu():
    """Menu pro admina"""
    restaurants = db.get_all_restaurants()
    couriers = db.get_all_couriers()
    stats = db.get_statistics()
    return render_template('admin_menu.html', 
                         restaurants=restaurants, 
                         couriers=couriers,
                         stats=stats)

@app.route('/rate', methods=['GET', 'POST'])
def rate():
    """Stránka pro hodnocení"""
    if request.method == 'POST':
        try:
            # Získej data z formuláře
            restaurant_id = int(request.form['restaurant_id'])
            courier_id = int(request.form['courier_id'])
            restaurant_rating = int(request.form['restaurant_rating'])
            courier_rating = int(request.form['courier_rating'])
            food_temp = int(request.form['food_temperature'])
            food_fresh = int(request.form['food_freshness'])
            
            # STRATEGY PATTERN - Validuj hodnocení
            strategy = StarRatingStrategy()
            if not all([
                strategy.is_valid(restaurant_rating),
                strategy.is_valid(courier_rating),
                strategy.is_valid(food_temp),
                strategy.is_valid(food_fresh)
            ]):
                flash('Všechna hodnocení musí být mezi 1 a 5!', 'error')
                return redirect(url_for('rate'))
            
            # OBSERVER PATTERN - Automaticky aktualizuje průměry
            rating_service.add_rating(
                restaurant_id, courier_id, restaurant_rating,
                courier_rating, food_temp, food_fresh
            )
            
            # Pokud je zaškrtnuto Golden Star
            if request.form.get('golden_star'):
                db.set_golden_star(restaurant_id)
                flash(f'⭐ Golden Star nastavena!', 'success')
            
            flash('✅ Hodnocení úspěšně přidáno!', 'success')
            return redirect(url_for('customer_menu'))
            
        except Exception as e:
            flash(f'❌ Chyba: {str(e)}', 'error')
            return redirect(url_for('rate'))
    
    # GET request - zobraz formulář
    restaurants = db.get_all_restaurants()
    couriers = db.get_all_couriers()
    return render_template('rate.html', restaurants=restaurants, couriers=couriers)

@app.route('/top3')
def top3():
    """Zobrazí TOP 3 restaurace"""
    top_restaurants = db.get_top_3_restaurants()
    return render_template('top3.html', top_restaurants=top_restaurants)

# === ADMIN SPRÁVA ===

@app.route('/admin/add_restaurant', methods=['POST'])
def admin_add_restaurant():
    """Admin přidá novou restauraci"""
    try:
        name = request.form['name']
        if name and name.strip():
            db.add_restaurant(name.strip())
            flash(f'✅ Restaurace "{name}" byla přidána!', 'success')
        else:
            flash('❌ Název restaurace nesmí být prázdný!', 'error')
    except Exception as e:
        flash(f'❌ Chyba: {str(e)}', 'error')
    return redirect(url_for('admin_menu'))

@app.route('/admin/delete_restaurant/<int:restaurant_id>')
def admin_delete_restaurant(restaurant_id):
    """Admin smaže restauraci"""
    try:
        restaurant = db.get_restaurant(restaurant_id)
        if restaurant:
            db.delete_restaurant(restaurant_id)
            flash(f'✅ Restaurace byla smazána!', 'success')
        else:
            flash('❌ Restaurace nenalezena!', 'error')
    except Exception as e:
        flash(f'❌ Chyba: {str(e)}', 'error')
    return redirect(url_for('admin_menu'))

@app.route('/admin/add_courier', methods=['POST'])
def admin_add_courier():
    """Admin přidá nového kurýra"""
    try:
        name = request.form['name']
        if name and name.strip():
            db.add_courier(name.strip())
            flash(f'✅ Kurýr "{name}" byl přidán!', 'success')
        else:
            flash('❌ Jméno kurýra nesmí být prázdné!', 'error')
    except Exception as e:
        flash(f'❌ Chyba: {str(e)}', 'error')
    return redirect(url_for('admin_menu'))

@app.route('/admin/delete_courier/<int:courier_id>')
def admin_delete_courier(courier_id):
    """Admin smaže kurýra"""
    try:
        courier = db.get_courier(courier_id)
        if courier:
            db.delete_courier(courier_id)
            flash(f'✅ Kurýr byl smazán!', 'success')
        else:
            flash('❌ Kurýr nenalezen!', 'error')
    except Exception as e:
        flash(f'❌ Chyba: {str(e)}', 'error')
    return redirect(url_for('admin_menu'))

if __name__ == '__main__':
    # Vytvoř databázi pokud neexistuje
    db.init_database()
    
    # Naplň testovacími daty pokud je databáze prázdná
    if len(db.get_all_restaurants()) == 0:
        db.seed_data()
    
    print("=" * 50)
    print("🚀 Aplikace běží na: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, host='127.0.0.1', port=5000)
