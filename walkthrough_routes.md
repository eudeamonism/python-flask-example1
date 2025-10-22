# FLASK API Walkthrough

We create endpoints and test them with Postman

## Setting up app.py

### Modules

```python
from flask import Flask, request, jsonify
import logging

app = Flask(__name__)
```

`Flask(__name__)` refers to the app.py file

### Logging configuration

```python
logging.basicConfig(
    filename='output/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

### Create an In-memory 'Database'

```python
stores = [
    {
        "name": "Store A",
        "items": [
            {"name": "Chair", "price": 10.99},
        ]
    }
]
```

## Routes

Creating a simple route that merely sends back the database to Postman

```python
@app.get('/store')
def get_stores():
    return {"stores": stores}, 200
```
### See app.js for other routes