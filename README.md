Every time the terminal is closed first run these commands

    pipenv shell
    export FLASK_APP=app.py
    export FLASK_ENV=development
    flask run

# Superheroes API

## Description
This is a Flask API for tracking heroes and their superpowers.  
It allows you to view heroes, powers, update power descriptions, and assign powers to heroes.

## Setup Instructions

1. Clone the repository.
2. Install dependencies and activate virtual environment:
   ```bash
   pipenv install
   pipenv shell

Run database migrations:

flask db upgrade


Seed the database:

python seed.py


Start the server:

flask run


The API will be available at http://127.0.0.1:5000/

Routes

GET /heroes – Get all heroes

GET /heroes/<id> – Get a specific hero and their powers

GET /powers – Get all powers

GET /powers/<id> – Get a specific power

PATCH /powers/<id> – Update a power's description

POST /hero_powers – Assign a power to a hero with a strength

Testing

Use Postman or any API client to test the routes.
Send requests using the specified methods (GET, PATCH, POST) and provide JSON data in the body for POST and PATCH routes.

Notes

Power descriptions must be at least 20 characters.

HeroPower strength must be one of: "Strong", "Weak", "Average".
