
import requests

from django.shortcuts import render


# Weather dashboard function
def dashboard(request):

    # Get city name from search box
    city = request.GET.get('city', 'Hyderabad').strip()

    # Default values
    weather = None
    error = None

    try:

        # --------------------------------
        # PART 1: GEOCODING API
        # --------------------------------

        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            'name': city,
            'count': 1,
            'language': 'en',
            'format': 'json'
        }

        geo_response = requests.get(
            geo_url,
            params=geo_params,
            timeout=15
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

        # Check whether city exists
        if not geo_data.get('results'):

            error = "City not found. Please enter a valid city."

        else:

            # Get first matching city
            location = geo_data['results'][0]

            latitude = location['latitude']
            longitude = location['longitude']

            # --------------------------------
            # PART 2: WEATHER FORECAST API
            # --------------------------------

            weather_url = "https://api.open-meteo.com/v1/forecast"

            weather_params = {
                'latitude': latitude,
                'longitude': longitude,

                'current': (
                    'temperature_2m,'
                    'relative_humidity_2m,'
                    'apparent_temperature,'
                    'is_day,'
                    'precipitation,'
                    'weather_code,'
                    'wind_speed_10m'
                ),

                'timezone': 'auto'
            }

            weather_response = requests.get(
                weather_url,
                params=weather_params,
                timeout=15
            )

            weather_response.raise_for_status()

            weather_data = weather_response.json()

            # Extract current weather
            current = weather_data['current']

            # --------------------------------
            # PART 3: WEATHER CONDITIONS
            # --------------------------------

            weather_codes = {

                0: 'Clear Sky',
                1: 'Mainly Clear',
                2: 'Partly Cloudy',
                3: 'Overcast',

                45: 'Fog',
                48: 'Depositing Rime Fog',

                51: 'Light Drizzle',
                53: 'Moderate Drizzle',
                55: 'Dense Drizzle',

                56: 'Light Freezing Drizzle',
                57: 'Dense Freezing Drizzle',

                61: 'Slight Rain',
                63: 'Moderate Rain',
                65: 'Heavy Rain',

                66: 'Light Freezing Rain',
                67: 'Heavy Freezing Rain',

                71: 'Slight Snow',
                73: 'Moderate Snow',
                75: 'Heavy Snow',

                77: 'Snow Grains',

                80: 'Slight Rain Showers',
                81: 'Moderate Rain Showers',
                82: 'Violent Rain Showers',

                85: 'Slight Snow Showers',
                86: 'Heavy Snow Showers',

                95: 'Thunderstorm',
                96: 'Thunderstorm with Slight Hail',
                99: 'Thunderstorm with Heavy Hail'
            }

            # --------------------------------
            # PART 4: STORE WEATHER DATA
            # --------------------------------

            weather = {

                'city': location['name'],

                'country': location.get('country', ''),

                'temperature': current['temperature_2m'],

                'feels_like': current['apparent_temperature'],

                'condition': weather_codes.get(
                    current['weather_code'],
                    'Unknown Weather'
                ),

                'humidity': current['relative_humidity_2m'],

                'wind_speed': current['wind_speed_10m'],

                'precipitation': current['precipitation'],

                'is_day': current['is_day'],

                'time': current['time']
            }

            # Debug information in terminal
            print("City:", weather['city'])
            print("Temperature:", weather['temperature'])
            print("Humidity:", weather['humidity'])
            print("Wind Speed:", weather['wind_speed'])

    # --------------------------------
    # PART 5: HANDLE ERRORS
    # --------------------------------

    except requests.exceptions.Timeout:

        error = "Weather service took too long. Please try again."

    except requests.exceptions.RequestException:

        error = "Unable to connect to weather service. Check your internet."

    except (KeyError, ValueError, TypeError):

        error = "Unable to process weather information."

    # --------------------------------
    # PART 6: SEND DATA TO HTML
    # --------------------------------

    context = {
        'weather': weather,
        'error': error,
        'searched_city': city
    }

    return render(
        request,
        'weather/dashboard.html',
        context
    )
