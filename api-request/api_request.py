import requests

access_key = '574210e9d0374bbddd56b828653059a6'
api_url = f"http://api.weatherstack.com/current?access_key={access_key}&query=Mumbai"

def fetch_data():
    print('Fetching weatherdata from Weather API...')
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response recieved successfully")
        print(response.json()) 

    except requests.exceptions.RequestException as e:
        print(f'An Error Occurred: {e}')
        raise 

def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'Mumbai, India', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'Mumbai', 'country': 'India', 'region': 'Maharashtra', 'lat': '18.975', 'lon': '72.826', 'timezone_id': 'Asia/Kolkata', 'localtime': '2025-09-30 00:15', 'localtime_epoch': 1759191300, 'utc_offset': '5.50'}, 'current': {'observation_time': '06:45 PM', 'temperature': 24, 'weather_code': 356, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0026_heavy_rain_showers_night.png'], 'weather_descriptions': ['Rain, Rain Shower'], 'astro': {'sunrise': '06:29 AM', 'sunset': '06:28 PM', 'moonrise': '01:35 PM', 'moonset': 'No moonset', 'moon_phase': 'Waxing Gibbous', 'moon_illumination': 50}, 'air_quality': {'co': '123.85', 'no2': '5.65', 'o3': '55', 'so2': '3.95', 'pm2_5': '14.35', 'pm10': '23.35', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 31, 'wind_degree': 194, 'wind_dir': 'SSW', 'pressure': 1007, 'precip': 0.1, 'humidity': 94, 'cloudcover': 100, 'feelslike': 26, 'uv_index': 0, 'visibility': 2, 'is_day': 'no'}}
