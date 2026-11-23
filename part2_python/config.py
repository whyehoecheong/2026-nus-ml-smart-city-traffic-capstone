# Centralized Configurations and Constants
RANDOM_SEED = 42
GRAIN_RULE = '1h'

# Weather Categorization Proxies
SEVERE_WEATHER_PROXIES = {'Thunderstorm', 'Snow', 'Squall', 'Tornado'}
LOW_VISIBILITY_PROXIES = {'Fog', 'Mist', 'Haze', 'Smoke'}

# Explicit Severity Order
WEATHER_SEVERITY = [
    'Thunderstorm', 'Squall', 'Tornado', 'Snow', 'Rain', 'Drizzle',
    'Mist', 'Smoke', 'Haze', 'Fog', 'Clouds', 'Clear'
]
WEATHER_SEVERITY_MAP = {weather: i for i, weather in enumerate(WEATHER_SEVERITY)}
