import pandas as pd
import schedule 
import time 

from flights_collector import collect_flights 

from config import CSV_FILE,EXCEL_FILE 


def run_collection():
    print("\nStarting flight collection...") 

    routes = pd.read_csv("routes.csv")

    all_flights=[] 

    for _,route in routes.iterrows():
        origin=route['departure_id']
        destination=route['arrival_id']
        travel_date = pd.to_datetime(route["outbound_date"], dayfirst=True).strftime("%Y-%m-%d")
        try:
            print(f'searching :{origin} -> {destination}')
            flights=collect_flights(origin,destination,travel_date)
            all_flights.extend(flights)
        except Exception as e:
            print(f'error for {origin} -> {destination}: {e}')
    new_data=pd.DataFrame(all_flights)
        # Append to CSV
    new_data.to_csv(
        CSV_FILE,
        mode="a",
        header=not __import__("os").path.exists(CSV_FILE),
        index=False
    )

    # Update Excel with all historical records
    if __import__("os").path.exists(EXCEL_FILE):
        old_data = pd.read_excel(EXCEL_FILE)
        combined = pd.concat(
            [old_data, new_data],
            ignore_index=True
        )
    else:
        combined = new_data

    combined.to_excel(EXCEL_FILE, index=False)

    print(f"Collected {len(new_data)} flight records.")
    print("CSV and Excel updated.")


# Run immediately once
run_collection()

# Repeat every 15 minutes
schedule.every(2).minutes.do(run_collection)

while True:
    schedule.run_pending()
    time.sleep(1)