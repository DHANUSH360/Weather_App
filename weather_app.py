import requests   # This library is used to send request to the API

# Step 1: Store your API key here
api_key = "YOUR_API_KEY"

# Step 2: Take city name from user
city = input("Enter city name: ")

# Step 3: Create API URL
# This URL sends request to OpenWeatherMap
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Step 4: Send request to API
response = requests.get(url)

# Step 5: Convert response into JSON (dictionary format)
data = response.json()

# Step 6: Check if city is valid
if data["cod"] == 200:

    # Extract required data
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    # Display output
    print("\n--- Weather Details ---")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Condition:", weather)

else:
    # If city name is wrong
    print("City not found ")




