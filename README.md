# Agentic Weather App

A lightweight Flask weather dashboard that uses the [Open-Meteo](https://open-meteo.com/) APIs to resolve a city name and display its current weather.

The page provides a city search, weather condition icon, temperature, humidity, wind speed, and a dynamic theme based on the reported conditions.

## Features and enhancements


- City geocoding through Open-Meteo
- Current temperature, humidity, wind speed, and condition
- Celsius and Fahrenheit support
- Five-minute in-memory response cache
- Dynamic weather and temperature themes
- Keyboard-friendly search with Enter-key support
- Loading, validation, and network error states

## Technology

- Python 3.9 or higher
- Flask
- Requests
- Open-Meteo Geocoding and Forecast APIs
- HTML, CSS, and vanilla JavaScript

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ibnehussain/agenticweatherapp.git
cd agenticweatherapp
```

### 2. Create and activate a virtual environment

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

Open <http://127.0.0.1:5000/> in a browser.

Flask runs with debug mode enabled by `app.py`; for a production deployment, use a production WSGI server and disable debug mode.

## API

### `GET /api/weather`

Returns current weather for a resolved city.

Query parameters:

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `city` | Yes | - | City name to search for |
| `unit` | No | `celsius` | `celsius` or `fahrenheit`; `f` is accepted as an alias |

Example:

```bash
curl "http://127.0.0.1:5000/api/weather?city=London&unit=celsius"
```

Successful response:

```json
{
  "city": "London",
  "country": "United Kingdom",
  "temperature": 12.3,
  "humidity": 81,
  "wind_speed": 14.8,
  "description": "Overcast",
  "icon": "☁️"
}
```

Error responses:

| Status | Meaning |
| --- | --- |
| `400` | The `city` parameter is missing |
| `404` | The city could not be found |
| `502` | The upstream weather service is unavailable |

### Health and version endpoints

```text
GET /health
GET /version
```

They return service status and the application version.

## Testing

Run the test suite with:

```bash
python -m pytest
```

The tests cover the homepage, static assets, health and version endpoints, route registration, and missing-city validation.

## Project Structure

```text
app.py                         Flask application and page routes
routes/
  weather_routes.py            /api/weather endpoint
services/
  geocode_service.py           City-to-coordinate lookup
  weather_service.py           Forecast retrieval and normalization
  weather_codes.py             WMO weather-code descriptions and icons
  cache.py                     In-memory TTL cache
templates/
  index.html                   Weather dashboard template
static/
  css/style.css                Dashboard styles and themes
  js/app.js                    Browser-side search and rendering
tests/
  test_app.py                  Flask route tests
```

## How It Works

1. The browser sends a city name to `/api/weather`.
2. The server geocodes the city with Open-Meteo.
3. The coordinates are sent to the Open-Meteo Forecast API.
4. WMO weather codes are converted into descriptions and icons.
5. The normalized result is cached in memory for five minutes.
6. The dashboard renders the result and applies a matching theme.

No API key is required by the current implementation.
