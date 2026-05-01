import requests
import time

URL = "http://127.0.0.1:8001/send-confirmation"
TEST_EMAIL = "jeevanyadlapalli24@gmail.com"

def test_performance():
    print(f"Testing FastAPI Response Time for {TEST_EMAIL}...")
    
    start = time.time()
    try:
        response = requests.post(URL, json={"email": TEST_EMAIL})
        data = response.json()
        end = time.time()
        
        total_time = end - start
        
        print("\n--- RESULTS ---")
        print(f"Server Response: {data['message']}")
        print(f"Internal Processing Time: {data['latency_seconds']} seconds")
        print(f"Total Network Latency: {round(total_time, 4)} seconds")
        print("\nPRO TIP: Notice how the total time is under 1 second, even though sending a real email usually takes 3-5 seconds. This is the power of FastAPI BackgroundTasks!")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you are running 'python fastapi_server.py' in a separate terminal first!")

if __name__ == "__main__":
    test_performance()
