import json, os
from dotenv import load_dotenv
def load_config(config_file: str = "config/config.json") -> dict:
    load_dotenv()  # Load environment variables from .env file
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)        
    except FileNotFoundError:
        print(f"Configuration file {config_file} not found.")
        return {}
    except json.JSONDecodeError:
        print(f"Error decoding JSON from {config_file}.")
        return {}
    config['api_key'] = os.getenv('API_KEY', config.get('api_key', ''))
    return config  