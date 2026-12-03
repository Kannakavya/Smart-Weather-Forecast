# Smart Weather Forecast 🌦️

## Project Overview
Smart Weather Forecast is a Django-based web application that allows users to check weather information for different cities. It provides a simple and user-friendly dashboard to view weather details.

## Project Screenshot

![Smart Weather Dashboard](./Screenshots/weather-dashboard.png)

## Features
- Search weather information by city.
- Display current weather conditions.
- Show temperature and humidity (if implemented).
- User-friendly dashboard.
- Dynamic weather information.

## Technologies Used
- Python
- Django
- HTML
- CSS
- JavaScript
- Weather API

## Project Structure
```text
SmartWeather/
├── accounts/
├── config/
├── weather/
│   ├── migrations/
│   ├── templates/
│   │   └── weather/
│   │       └── dashboard.html
│   ├── views.py
│   └── urls.py
├── manage.py
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/Kannakavya/Smart-Weather-Forecast.git
```

2. Open the project folder:
```bash
cd Smart-Weather-Forecast
```

3. Create a virtual environment:
```bash
python -m venv myenv
```

4. Activate the environment on Windows:
```bash
myenv\Scripts\activate
```

5. Install dependencies:
```bash
pip install django requests
```

6. Run database migrations:
```bash
python manage.py migrate
```

7. Start the development server:
```bash
python manage.py runserver
```

8. Open in your browser:
```text
http://127.0.0.1:8000/
```

## Developer
Kanna Kavya

## GitHub
https://github.com/Kannakavya