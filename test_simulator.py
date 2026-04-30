import requests
import json
import time

def mount_and_test():
    print("Loading app_config.json...")
    with open('app_config.json', 'r') as f:
        data = json.load(f)
        
    print("Sending configuration to the FastAPI Simulator (http://127.0.0.1:8080/simulate/start)...")
    try:
        response = requests.post('http://127.0.0.1:8080/simulate/start', json={'config': data})
        print("\n--- Simulator Response ---")
        print(json.dumps(response.json(), indent=2))
        
        print("\nSuccess! The endpoints are now live.")
        print("You can test the generated API in your browser by visiting:")
        print("http://127.0.0.1:8080/simulate/dynamic/api/contacts")
        
    except requests.exceptions.ConnectionError:
        print("\nERROR: Could not connect to the simulator.")
        print("Please make sure you have the simulator running in another terminal window:")
        print("uvicorn runtime.app:app --port 8080 --reload")

if __name__ == "__main__":
    mount_and_test()
