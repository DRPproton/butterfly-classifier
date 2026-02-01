import requests

# URL for local testing of the container
url = "http://localhost:8080/predict"

# Sample image URL
image_url = "https://i2.wp.com/www.dorsetbutterflies.com/wordpress/wp-content/uploads/2018/08/Adonis-Blue-James-Gould-2017-crop.jpg?fit=2103%2C1402&ssl=1"

data = {"url": image_url}

print(f"Sending request to {url} with image {image_url}...")

try:
    response = requests.post(url, json=data)
    response.raise_for_status()
    print("Prediction Result:", response.json())
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
    if response := getattr(e, 'response', None):
        print("Status Code:", response.status_code)
        print("Response Text:", response.text)
