import json
import os
import logging

#Logging
LOG_FILE = os.path.join("logs", "app.log")
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

#default data file path
DATA_FILE = os.path.join("data", "gradebook.json")

def load_data():
    """We will load data from the JSONfile, and if the file is not found we return empty"""
    if not os.path.exists(DATA_FILE):
        logging.info(f"{DATA_FILE} not found. Beginning with empty data.")
        return {"students": [], "courses": [], "enrollments": []}
    
    #open the file and load the data, if there is an error in decoding the JSON, we log the error and return empty data
    try:
        with open(DATA_FILE, 'r', encoding="utf-8") as f:
            data = json.load(f)
            logging.info(f"Data loaded successfully from {DATA_FILE}")
            return data
    except json.JSONDecodeError:
        logging.error(f"Error decoding JSON in {DATA_FILE}")
        print('Warning: Data file is corrupted. Starting with empty data.')
        return {"students": [], "courses": [], "enrollments": []}
    except Exception as e:
        logging.error(f"Unexpected error loading data: {e}")
        print(f"Error loading data: {e}")
        return {"students": [], "courses": [], "enrollments": []}

def save_data(data):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
            logging.info(f"Data saved successfully to {DATA_FILE}")
    except Exception as e:
        logging.error(f"Error saving data: {e}")
        print(f"Error saving data: {e}")