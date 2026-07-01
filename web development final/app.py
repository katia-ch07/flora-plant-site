# This is the main server file that handles all page routing links and connects our database tables

from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, User, Plant, Favorite

app = Flask(__name__)

# Configures the application to point to our SQLite database file inside the instance folder
#(Palletsprojects.com, 2024)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///plants.db'

# Turning off modification tracking because it is not needed and wastes extra system memory
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# This secret key is used by Flask to keep our login session cookies and flash alerts safe and secure
app.config['SECRET_KEY'] = 'flora_secret_student_key_2026'

# This line hooks up our database models from models.py to this running Flask application configuration
db.init_app(app)


# Helper function to automatically load our 10 unique plants into the database if they are not there yet
def seed_database():
    # If the database is completely empty, this query returns None so we know it is safe to add plants
    if Plant.query.first() is None:
        
        # A list containing detailed records for our 10 house plants with cool descriptions and quiz traits
        plant_data = [
            {
                "name": "Monstera Deliciosa",
                "description": "Known as the Swiss Cheese Plant, its leaves naturally develop elegant cuts and holes to let jungle light pass through. It is a striking statement piece that brings an instant tropical rainforest atmosphere to any room.",
                "image": "hero-plant.jpg",
                "light": "bright",
                "care_level": "moderate"
            },
            {
                "name": "English Lavender",
                "description": "Famous for its stunning purple blooms and soothing, relaxing aroma. It has been used for centuries to relieve stress and improve sleep, making it a wonderful sensory addition to a sunny window sill.",
                "image": "lavander.jpg",
                "light": "bright",
                "care_level": "moderate"
            },
            {
                "name": "Fittonia",
                "description": "Also called the Nerve Plant due to its intense, bright pink or white vein patterns. It is a dramatic little plant that will visibly 'faint' and droop when thirsty, completely bouncing back to life a few hours after watering.",
                "image": "fittonia.jpg",
                "light": "medium",
                "care_level": "expert"
            },
            {
                "name": "String of Pearls",
                "description": "A unique cascading succulent with spherical leaves that look exactly like a necklace of green pearls. In the wild, these round leaves minimize surface area to conserve water during dry spells.",
                "image": "stringofpearls.jpg",
                "light": "bright",
                "care_level": "expert"
            },
            {
                "name": "Zebra Plant",
                "description": "Features dark green leaves accented by crisp, bold white horizontal stripes reminiscent of a zebra. It produces beautiful yellow flower spikes and thrives in warm, humid spaces like a bright bathroom.",
                "image": "zebraplant.jpg",
                "light": "bright",
                "care_level": "expert"
            },
            {
                "name": "Croton",
                "description": "Boasts some of the boldest, most fiery autumn colors in the plant world, including deep reds, bright yellows, and oranges. The more bright light it receives, the more intense and vibrant its color patterns become.",
                "image": "crotom.jpg",
                "light": "bright",
                "care_level": "expert"
            },
            {
                "name": "Calathea Triostar",
                "description": "A breathtaking plant featuring pastel pink, cream, and green variegated leaves. It is nicknamed the 'Prayer Plant' because it folds its leaves upwards at night as if praying, exposing its deep purple undersides.",
                "image": "calatheatriostar.jpg",
                "light": "medium",
                "care_level": "expert"
            },
            {
                "name": "Polka Dot Plant",
                "description": "An eye-catching plant covered in artistic splashes and speckles of bright pink. It adds a cheerful splash of color to small indoor spaces and likes consistent moisture to keep its patterns looking vivid.",
                "image": "polkadotplant.jpg",
                "light": "medium",
                "care_level": "moderate"
            },
            {
                "name": "Chinese Money Plant",
                "description": "Features perfectly circular, dark green leaves floating on delicate stems, resembling coins. Also known as the friendship plant because it grows mini offsets that are incredibly easy to clip off and share with friends.",
                "image": "chinesemoneyplant.jpg",
                "light": "bright",
                "care_level": "easy"
            },
            {
                "name": "Aloe Vera",
                "description": "A classic succulent with thick, fleshy leaves containing a soothing gel used worldwide for treating minor burns. It is extremely self-sufficient, storing tons of water in its leaves so it can tolerate being forgotten.",
                "image": "aloeverra.jpg",
                "light": "bright",
                "care_level": "easy"
            },
            {
                "name": "Pink Syngonium",
                "description": "Also known as the Arrowhead Vine due to its distinctly shaped leaves. It starts as a compact, soft pink clump but naturally shifts into an elegant trailing vine as it matures over time.",
                "image": "pinksyngonium.jpg",
                "light": "medium",
                "care_level": "easy"
            }
        ]
        
        # This loops through our list above and creates a row object for each plant to add to the table
        for data in plant_data:
            new_plant = Plant(
                name=data["name"],
                description=data["description"],
                image=data["image"],
                light=data["light"],
                care_level=data["care_level"]
            )
            db.session.add(new_plant)
        
        # Saves everything permanently into our SQLite plants.db database file
        db.session.commit()

# This block forces Flask to create the database tables safely before any webpage loads up
# (Palletsprojects.com, 2026)
with app.app_context():
    db.create_all()     # Creates the database file and empty tables if they don't exist yet
    seed_database()     # Runs our helper function to automatically fill in the 10 plants

# Route for loading our main landing home page layout
# (Palletsprojects.com, 2024)
@app.route('/')
def index():
    return render_template('index.html')


# Route that handles showing the register form and saving new users when they hit submit
# (Palletsprojects.com, 2024)
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Grabs the text typed into the form input fields using their HTML name attributes
        user_name = request.form.get('username')
        user_email = request.form.get('email')
        user_pass = request.form.get('password')
        
        # Queries our database to see if a row already contains this username or email to prevent duplicates
        existing = User.query.filter((User.username == user_name) | (User.email == user_email)).first()
        if existing:
            # Displays a flash alert banner at the top of the template page
            flash('This username or email is already taken!', 'danger')
            return redirect(url_for('register'))
            
        # Creates a new database row inside the User table using our input variables
        new_user = User(username=user_name, email=user_email, password=user_pass)
        db.session.add(new_user)
        db.session.commit()
        # Give a success message and send them to the login page
        flash('Registration complete! Please log in below.', 'success')
        return redirect(url_for('login'))

    # If it is a normal page click (GET request), just open the registration form page 
    return render_template('register.html')


# Route that processes user credentials and authenticates their browser session
@app.route('/login', methods=['GET', 'POST'])
def login():
    # Check if they are trying to submit login info
    if request.method == 'POST':
        user_name = request.form.get('username')
        user_pass = request.form.get('password')
        
        # Searches the table to check if there is an exact row match for both username and password
        found_user = User.query.filter_by(username=user_name, password=user_pass).first()
        if found_user:
            # Stores the logged-in user identification information inside the secure browser session cookies
            #(Palletsprojects.com, 2024)
            session['user_id'] = found_user.id
            session['username'] = found_user.username
            # Show a friendly welcome back banner with their username
            flash(f'Welcome back to Flora, {found_user.username}!', 'success')
            return redirect(url_for('index'))
        else: # If information is wrong, show an error banner
            flash('Invalid login credentials, please try again.', 'danger')
            
    return render_template('login.html') # Show the login page template


# Route that logs a user out by clearing the active login session keys out of memory
@app.route('/logout')
def logout():
    session.clear() # Wipes the user_id information out of the active cookie tracking memory
    flash('Logged out successfully.', 'info')
    return redirect(url_for('index'))


# Route that fetches all 10 plants out of our database to display inside our dynamic plant catalog gallery
@app.route('/plants')
def plants():
    # Retrieves all records from the plant table as a standard python list to send over
    all_items = Plant.query.all()
    # Send the list of plants over to the plants.html template so it can display them in a grid
    return render_template('plants.html', plants=all_items)


# Route that handles the selection filters for our interactive plant finder matching quiz
@app.route('/finder', methods=['GET', 'POST'])
def finder(): # Check if the user answered the quiz questions and hit submit
    if request.method == 'POST':
        # Grabs the specific choices chosen by the user in the form options
        user_light = request.form.get('light')
        user_care = request.form.get('care_level')
        
        # Filters our plant rows to extract only the ones that match the chosen light and care choices
        results = Plant.query.filter_by(light=user_light, care_level=user_care).all()
        # Returns the finder template while injecting our filtered results list and setting the flag to True
        return render_template('finder.html', plants=results, filtered=True)
 # If they just landed on the quiz page, set filtered to False so it doesn't show any results yet
    return render_template('finder.html', filtered=False)


# Route that displays saved plant records linked explicitly to the logged-in user profile id
@app.route('/favorites')
def favorites():
    # If the user_id key does not exist inside the active session, it means they are an unverified guest
    if 'user_id' not in session:
        # Don't let them look at favorites if they are not logged in, tell them to log in first
        flash('Please log in to view your saved items.', 'warning')
        return redirect(url_for('login'))
        
    # Searches the favorites junction table to pick out only the items that match our active user id
    saved_items = Favorite.query.filter_by(user_id=session['user_id']).all()
    return render_template('favorites.html', favorites=saved_items)


# Route endpoint that processes the form button action to create a new user favorite relationship mapping
@app.route('/add_favorite/<int:plant_id>', methods=['POST'])
def add_favorite(plant_id): # Stop them if they try to favorite a plant without being logged into an account
    if 'user_id' not in session:
        flash('You must have an account to save plants!', 'warning')
        return redirect(url_for('login'))
        
    # Validation step to ensure this specific user has not already saved this identical plant row
    already_saved = Favorite.query.filter_by(user_id=session['user_id'], plant_id=plant_id).first()
    if not already_saved: # If it is not saved yet, make a new favorite entry and save it to the database file
        new_fav = Favorite(user_id=session['user_id'], plant_id=plant_id)
        db.session.add(new_fav)
        db.session.commit()
        flash('Added to your favorite greenhouse collection!', 'success')
    else: # If it is already there, don't add it again and show an info alert
        flash('This plant is already saved in your favorites collection!', 'info')
    # Take them back to the main plant catalog page
    return redirect(url_for('plants'))


if __name__ == '__main__':
    # Starts up the local application server with active debug reloading enabled for troubleshooting
    app.run(debug=True)