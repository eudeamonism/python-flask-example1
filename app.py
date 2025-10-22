from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

# Configure Logging
logging.basicConfig(
    filename='output/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

stores = [
    {
        "name": "Store A",
        "items": [
            {"name": "Chair", "price": 10.99},
        ]
    }
]


@app.get('/store')
def get_stores():    return {"stores": stores}, 200

@app.post('/store')
def create_store():
    request_data = request.get_json()
    new_store = {
        "name": request_data['name'],
        "items": request_data.get('items', [])
    }
    stores.append(new_store)

    logging.info(f"Created new store: {new_store['name']} with items: {new_store['items']}")
    return new_store, 201

# Adding to a specific store
@app.post('/store/<string:name>/item')
def create_item(name):
    request_data = request.get_json()
    for store in stores:
        if store["name"] == name:
            new_item = {"name": request_data['name'], "price": request_data['price']}
            store["items"].append(new_item)
            return new_item, 201
    return {"message": "Store not found"}, 404