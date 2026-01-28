import flask
import json
from flask import Flask, request, render_template

app = Flask(__name__)

# Global places data
places = []

def load_places():
    """Load places from JSON file into global places list"""
    global places
    with open('discover.json', 'r') as f:
        data = json.load(f)
        places = data['places']

# Initialize places data on startup
load_places()

# ---------------- Root Route ----------------
@app.route("/")
def index():
    return render_template('index.html')

# ---------------- Places Routes ----------------
@app.route("/api/places")
def get_places():
    return flask.jsonify(places)

@app.route("/api/places/<int:id>")
def get_place_by_id(id):
    for place in places:
        if place['id'] == id:
            return flask.jsonify(place)
    return flask.jsonify({"error": "Place not found"}), 404

@app.route("/api/places/category/<category>")
def get_places_by_category(category):
    filtered_places = [place for place in places if place['category'] == category]
    return flask.jsonify(filtered_places)

@app.route("/api/places/search", methods=['POST'])
def search_places():
    criteria = request.get_json()
    search_term = criteria.get('term', '').lower()
    category = criteria.get('category', '')
    
    filtered_places = [
        place for place in places
        if (search_term in place['name'].lower() or 
            search_term in place['description'].lower() or 
            search_term in place['location'].lower() if search_term else True)
        and (place['category'] == category if category and category != 'all' else True)
    ]
    
    return flask.jsonify(filtered_places)

if __name__ == "__main__":
    # Development server — use `flask run` or a production server for deployment
    app.run(debug=True, host="0.0.0.0", port=5500)