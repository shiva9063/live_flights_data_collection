
import os
import requests

from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SERPAPI_KEY")
def collect_flights(origin, destination, travel_date):

    params = {
        "engine": "google_flights",
        "departure_id": origin,
        "arrival_id": destination,
        "outbound_date": travel_date,
        'type':'2',
        "currency": "INR",
        "gl": "in",
        "hl": "en",
        "api_key": API_KEY
    }

    response = requests.get(
        "https://serpapi.com/search",
        params=params,
        timeout=60
    )

    if response.status_code != 200:
        print("Status Code:", response.status_code)
        try:
            print("Error Details:", response.json().get("error"))
        except ValueError:
            print("Error Details:", response.text)

        return []

    data = response.json()

    if "error" in data:
        raise RuntimeError(data["error"])

    flights = (
        data.get("best_flights", [])
        + data.get("other_flights", [])
    )

    records = []

    collected_at = datetime.now().astimezone().isoformat()

    for itinerary in flights:

        segments = itinerary.get("flights", [])

        if not segments:
            continue

        first = segments[0]
        last = segments[-1]

        records.append({
            "collected_at": collected_at,
            "origin": origin,
            "destination": destination,
            "airline": ", ".join(
                dict.fromkeys(
                    f.get("airline", "")
                    for f in segments
                    if f.get("airline")
                )
            ),
            "flight_numbers": ", ".join(
                f.get("flight_number", "")
                for f in segments
            ),
            "departure_time":
                first.get("departure_airport", {}).get("time"),

            "arrival_time":
                last.get("arrival_airport", {}).get("time"),

            "price": itinerary.get("price"),
            "duration_minutes":
                itinerary.get("total_duration"),

            "stops": len(segments) - 1,
            "travel_date": travel_date
        })

    return records