# Flora: Personal Flask Website

## Overview
Flora is a web application written in Python using the Flask framework. The platform acts as an interactive resource for plant care and collection management. Users can browse an indoor plant repository, run a personalized compatibility quiz, and save selected plants to a personal collection that persists across sessions.

## Features
- Interactive Specimen Guides: Renders dynamic data feeds containing specific maintenance requirements, light profiles, and custom imagery pulled from the database layout.
- Ambient Matching Filter: Evaluates specific lifestyle parameters regarding lighting and user schedule constraints against table columns to return tailored species suggestions.
- Authenticated Workspace: Implements secure user portals with automatic navigation layout adjustments depending on active session state.
- Unauthorized Write Prevention: Restricts data entry fields and favorites storage to valid accounts, prompting public visitors with temporary notification banners if access is denied.

## Downloading from VLE
1. Access the assignment portal using your verified student credentials.
2. Open the IY4103 course pathway and download the project folder.
3. Unpack the compressed project files onto your workstation:
   - Mac: Double-click the file to expand the contents in your current folder.
   - Windows: Right-click the folder, choose Extract All, and pick your destination.

## Virtual Environment Setup

Mac/Linux:
python3 -m venv .env
source .env/bin/activate

Windows:
python -m venv .env
.env\Scripts\activate

Visual Studio Code:
The application directory structure is built to integrate with Visual Studio Code automatically. When you start an integrated terminal, it hooks directly into this layout, showing the (.env) prefix to verify that dependencies are isolated.

## Install Requirements
To bring in all necessary architecture modules to your system environment, execute the installer command:

pip install -r requirements.txt

## Database Setup
This system stores tables locally using a standalone SQLite structure. Run these commands inside your active terminal thread to generate your empty tables:

python
from app import db
db.create_all()
exit()

## Running the Website
To kick off the local development script and open the hosting channel, execute:

python app.py

Once the loopback service is initialized, review the live system by pointing your browser to:
http://127.0.0.1:5000

## Login System
- Entry to collection features requires individuals to complete a registration form to create a new profile.
- Credentials undergo secure hashing before being written to storage tables.
- Route verification prevents unauthorized modification of user records, keeping data private to each account ID.
- Users can clear active session cookies instantly by clicking the sign-out button.

## Project Structure
project-folder/
├── app.py
├── models.py
├── requirements.txt
├── database.db
├── static/
│   ├── style.css
│   ├── script.js
│   └── images/
└── templates/
    ├── base.html
    ├── index.html
    ├── plants.html
    ├── finder.html
    ├── login.html
    └── register.html

## Notes
- Ensure your underlying operating system has an active installation of Python 3 configured in its global path.
- The isolated shell terminal environment must remain active during the entire testing sequence.