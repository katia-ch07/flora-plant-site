# This file sets up our database tables using Flask-SQLAlchemy

from flask_sqlalchemy import SQLAlchemy

# Initialize the SQLAlchemy object so we can use it to make models
db = SQLAlchemy()

class User(db.Model):
    """This table stores information about students/users who register an account.
    It saves their unique username, email, and password."""
    __tablename__ = 'users'
    # Creates columns for user identification and credentials (Palletsprojects.com, 2024)
    # and this is the unique ID number for each user, it increases automatically
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False) # Stores the username, it must be unique so two people cannot pick the same name
    email = db.Column(db.String(120), unique=True, nullable=False) # Stores the user email, also unique and cannot be left completely empty
    password = db.Column(db.String(255), nullable=False) # Simple text password and nullable=False means a password is required
    
    # A relationship link to find all favorites belonging to this specific user
    favorites = db.relationship('Favorite', backref='user', lazy=True) # backref='user' lets us call favorite.user to see who saved it


class Plant(db.Model):
    """This table holds the details for our 10 beautiful house plants.
    It includes fun facts, lighting needs, and care levels for the quiz."""
    __tablename__ = 'plants' # The name of our plant database table
    
    id = db.Column(db.Integer, primary_key=True) # The unique identification number for each individual plant item
    name = db.Column(db.String(100), nullable=False) # The name of the plant species, like Monstera or Aloe Vera
    description = db.Column(db.Text, nullable=False)     # Engaging, cool descriptions go here
    image = db.Column(db.String(255), nullable=False)     # Filename of the image (e.g., 'fittonia.jpg')
    light = db.Column(db.String(50), nullable=False)      # 'low', 'medium', or 'bright'
    care_level = db.Column(db.String(50), nullable=False) # 'easy', 'moderate', or 'expert'

    # A relationship link to see which users favorited this plant
    favorited_by = db.relationship('Favorite', backref='plant', lazy=True) # backref='plant' lets us quickly find plant details from a favorite row


class Favorite(db.Model):
    """This is a helper table that connects a User to a Plant when they 
    click "Save to Favorites". It records the user's ID and the plant's ID."""
    __tablename__ = 'favorites' # The name of our favorites junction table
    
    id = db.Column(db.Integer, primary_key=True)# Unique ID number for each row in the favorites table
    # Uses foreign keys to link rows in this table to specific rows in users and plants
    #(W3Schools, 2019))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False) # Links directly to the id column inside the users table so we know who saved it
    plant_id = db.Column(db.Integer, db.ForeignKey('plants.id'), nullable=False) # Links directly to the id column inside the plants table so we know which plant they saved