from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",              
        password="",             
        database="ayyappa_piligrims"  
    )

def login_required(view_func):
    def wrapper(*args, **kwargs):
        if not session.get('username'):
            flash("🔐 Please login to access this page.", "warning")
            return redirect(url_for('login'))
        return view_func(*args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

# 🪔 New: Function to get festivals dynamically
def get_festivals(year):
    festivals = [
        {
            "name": "Mandala Pooja",
            "date": date(year, 12, 27),  # Approximate date
            "description": "Completion of 41-day Mandala Vratham."
        },
        {
            "name": "Makaravilakku",
            "date": date(year, 1, 14),
            "description": "Most important festival, sighting of Makara Jyothi."
        },
        {
            "name": "Vishu",
            "date": date(year, 4, 14),
            "description": "Malayalam New Year festival."
        },
        {
            "name": "Onam",
            "date": date(year, 8, 28),  # Approximate
            "description": "Harvest festival of Kerala."
        },
        {
            "name": "Panguni Uthram",
            "date": date(year, 3, 28),  # Approximate
            "description": "Important day in Ayyappa temples."
        }
    ]
    return festivals

from datetime import datetime  # already imported, but keep at top

@app.route('/')
@login_required
def home():
    year = datetime.now().year
    return render_template('index.html', year=year)


@app.route('/story')
@login_required
def story():
    lang = request.args.get('lang', 'english')
    return render_template('story.html', lang=lang)

@app.route('/songs')
@login_required
def songs():
    return render_template('songs.html')

@app.route('/mantras')
@login_required
def mantras():
    return render_template('mantras.html')

@app.route('/108saranam')
@login_required
def ayyappa_108():
    return render_template('saranam108.html')

@app.route('/gallery')
@login_required
def gallery():
    return render_template('gallery.html')

@app.route('/location')
@login_required
def location():
    return render_template('location.html')

@app.route('/poojavidhanam')
@login_required
def poojavidhanam():
    return render_template('poojavidhanam.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if session.get('username'):
        return redirect(url_for('home'))

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']

        if not username or not email or not phone or not password:
            flash("⚠️ All fields are required.", "danger")
            return redirect(url_for('register'))

        db = get_db_connection()
        cursor = db.cursor()

        try:
            cursor.execute("INSERT INTO users (username, email, phone, password) VALUES (%s, %s, %s, %s)",
                           (username, email, phone, password))
            db.commit()
            flash(f"✅ Registration successful for **{username}**! Swamiye Saranam Ayyappa 🙏 Confirmation sent to {email} and {phone}.", "success")
            return redirect(url_for('login'))

        except mysql.connector.IntegrityError:
            flash("❌ Username or Email already exists. Try another.", "danger")
        finally:
            db.close()

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('username'):
        return redirect(url_for('home'))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
        user = cursor.fetchone()
        db.close()

        if user:
            session['username'] = username
            flash("🕉️ Swamiye Saranam Ayyappa! You are logged in.", "success")
            return redirect(url_for('home'))
        else:
            flash("❌ Invalid credentials. Please try again.", "danger")

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("👋 You have been logged out.", "info")
    return redirect(url_for('login'))

@app.route('/18steps')
@login_required
def eighteen_steps():
    lang = request.args.get('lang', 'english')
    return render_template('18steps.html', lang=lang)

# 🪔 New: Festivals page route
@app.route('/festivals')
@login_required
def festivals():
    year = datetime.now().year
    festival_list = get_festivals(year)
    return render_template('festivals.html', festivals=festival_list, year=year)
@app.route('/train')
@login_required
def train():
    from datetime import datetime
    year = datetime.now().year
    return render_template('train.html', year=year)
@app.route('/guide')
@login_required
def guide():
    return render_template('guide.html')
@app.route('/experiences')
@login_required
def experiences():
    return render_template('experiences.html')
@app.route("/contact")
def contact():
    return render_template("contact.html")



if __name__ == '__main__':
    app.run(debug=True)
