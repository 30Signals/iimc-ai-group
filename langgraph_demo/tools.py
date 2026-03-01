import wikipedia
import requests
from geopy.geocoders import Nominatim
from langchain_core.tools import tool

@tool
def wiki_search(query: str) -> str:
    """Search Wikipedia for information. Use this to find factual information on general topics, history, places, and people."""
    try:
        # Get a concise summary from Wikipedia
        return wikipedia.summary(query, sentences=5)
    except wikipedia.exceptions.DisambiguationError as e:
        return f"The search term is too ambiguous. It could refer to: {', '.join(e.options[:5])}. Please be more specific."
    except wikipedia.exceptions.PageError:
        return f"No Wikipedia page found for '{query}'."
    except Exception as e:
        return f"An error occurred while searching Wikipedia: {str(e)}"

@tool
def get_weather(city: str) -> str:
    """Get the current weather conditions for a given city parameter. Use this whenever asked about weather."""
    print(f"\n[TOOL CALL] get_weather triggered for city: '{city}'")
    try:
        # Format 3 gives a simple plain-text specific weather overview
        url = f"https://wttr.in/{city}?format=3"
        print(f"[TOOL HTTP] Fetching weather from: {url}")
        
        response = requests.get(url, timeout=10)
        print(f"[TOOL HTTP] Response Status Code: {response.status_code}")
        
        if response.status_code == 200:
            weather_text = response.text.strip()
            print(f"[TOOL RESULT] Weather API returned: '{weather_text}'")
            return weather_text
        else:
            print(f"[TOOL ERROR] Service returned status code {response.status_code}. Response text: {response.text}")
            return f"Failed to retrieve weather for {city}. Service returned status code {response.status_code}."
    except Exception as e:
         print(f"[TOOL EXCEPTION] An error occurred: {str(e)}")
         return f"An error occurred while fetching the weather: {str(e)}"

@tool
def exchange_rate(base_currency: str, target_currency: str) -> float:
    """Get the latest exchange rate from a base currency to a target currency (e.g., USD to EUR). Use this for cost calculations."""
    try:
         url = f"https://api.exchangerate-api.com/v4/latest/{base_currency.upper()}"
         response = requests.get(url, timeout=10)
         
         if response.status_code != 200:
             return f"Failed to retrieve exchange rates for {base_currency}."
             
         data = response.json()
         rates = data.get("rates", {})
         target_rate = rates.get(target_currency.upper())
         
         if target_rate:
             return target_rate
         else:
             return f"Could not find {target_currency} rate in the API response."
    except Exception as e:
         return f"An error occurred while fetching the exchange rate: {str(e)}"

@tool
def country_info(country_name: str) -> str:
    """Get high-level information about a country including its population, capital, languages, and region."""
    try:
        url = f"https://restcountries.com/v3.1/name/{country_name}"
        response = requests.get(url, timeout=10)
        
        if response.status_code != 200:
            return f"Failed to retrieve information for '{country_name}'."
            
        data = response.json()
        if not data:
            return f"No country found matching '{country_name}'."
            
        # The API can return multiple matches, we take the best (first) match
        country = data[0]
        
        name = country.get("name", {}).get("common", "Unknown")
        capital = ", ".join(country.get("capital", ["Unknown"]))
        region = country.get("region", "Unknown")
        population = country.get("population", "Unknown")
        
        # Format languages
        langs = country.get("languages", {})
        languages = ", ".join(langs.values()) if langs else "Unknown"
        
        # Format currencies
        currs = country.get("currencies", {})
        currencies = ", ".join([f"{v.get('name')} ({k})" for k, v in currs.items()]) if currs else "Unknown"
        
        info = f"Country: {name}\n"
        info += f"Capital: {capital}\n"
        info += f"Region: {region}\n"
        info += f"Population: {population:,}\n"  # Format with commas
        info += f"Languages: {languages}\n"
        info += f"Currencies: {currencies}"
        
        return info
    except Exception as e:
        return f"An error occurred while fetching country information: {str(e)}"

@tool
def get_coordinates(location: str) -> str:
    """Get the latitude and longitude coordinates for a city, landmark, or specific location using OpenStreetMap. Useful for route planning."""
    try:
        geolocator = Nominatim(user_agent="langgraph_travel_agent_demo")
        location_data = geolocator.geocode(location)
        
        if location_data:
            return f"Coordinates for {location_data.address}: Latitude {location_data.latitude}, Longitude {location_data.longitude}"
        else:
            return f"Could not find coordinates for '{location}'."
    except Exception as e:
        return f"An error occurred while fetching coordinates: {str(e)}"

# A convenient list of all tools to pass to the agent
ALL_TOOLS = [wiki_search, get_weather, exchange_rate, country_info, get_coordinates]
