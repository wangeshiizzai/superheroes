from flask import Flask
from flask_migrate import Migrate
from flask import request, jsonify
from models import Hero, Power, HeroPower, db


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# GET /heroes
@app.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([{"id": h.id, "name": h.name, "super_name": h.super_name} for h in heroes]), 200

# GET /heroes/<id>
@app.route('/heroes/<int:id>', methods=['GET'])
def get_hero_by_id(id):
    hero = Hero.query.get(id)
    if not hero: return {"error": "Hero not found"}, 404
    return {
        "id": hero.id, "name": hero.name, "super_name": hero.super_name,
        "hero_powers": [{
            "id": hp.id, "hero_id": hp.hero_id, "power_id": hp.power_id,
            "strength": hp.strength,
            "power": {"id": hp.power.id, "name": hp.power.name, "description": hp.power.description}
        } for hp in hero.hero_powers]
    }, 200

# GET /powers
@app.route('/powers', methods=['GET'])
def get_powers():
    powers = Power.query.all()
    return jsonify([{"id": p.id, "name": p.name, "description": p.description} for p in powers]), 200

# GET /powers/<id>
@app.route('/powers/<int:id>', methods=['GET'])
def get_power_by_id(id):
    power = Power.query.get(id)
    if not power: return {"error": "Power not found"}, 404
    return {"id": power.id, "name": power.name, "description": power.description}, 200

# PATCH /powers/<id>
@app.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power: return {"error": "Power not found"}, 404
    try:
        data = request.get_json()
        power.description = data.get("description")
        db.session.commit()
        return {"id": power.id, "name": power.name, "description": power.description}, 200
    except Exception:
        return {"errors": ["validation errors"]}, 400

# POST /hero_powers
@app.route('/hero_powers', methods=['POST'])
def create_hero_power():
    try:
        data = request.get_json()
        hp = HeroPower(hero_id=data["hero_id"], power_id=data["power_id"], strength=data["strength"])
        db.session.add(hp)
        db.session.commit()
        return {
            "id": hp.id, "hero_id": hp.hero_id, "power_id": hp.power_id, "strength": hp.strength,
            "hero": {"id": hp.hero.id, "name": hp.hero.name, "super_name": hp.hero.super_name},
            "power": {"id": hp.power.id, "name": hp.power.name, "description": hp.power.description}
        }, 201
    except Exception:
        return {"errors": ["validation errors"]}, 400


@app.route('/')
def home():
    return {'message': 'Superheroes API running'}

if __name__ == '__main__':
    app.run(debug=True)
