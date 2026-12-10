# ✈️ Live Flights Data Collection

A Python-based project to collect real-time flight information using the Google Flights API through SerpApi. The project automates flight data collection across multiple source and destination routes and stores the collected information in CSV and Excel formats.

## 🚀 Project Overview

This project is designed to collect flight information for multiple routes using Python and the SerpApi Google Flights engine.

It helps automate flight data gathering and organize the collected information for further analysis.

## ✨ Features

- Collect flight information for multiple routes.
- Automate flight searches using Python.
- Integrate with SerpApi Google Flights.
- Store collected flight data in CSV format.
- Export flight data to Excel format.
- Manage multiple flight routes using a CSV file.
- Organize project configuration separately.

## 🛠️ Technologies Used

- Python
- SerpApi
- Pandas
- CSV
- Excel

## 📂 Project Structure

```text
live_flights_data_collection/
│
├── flightsvenv/             # Virtual environment (not uploaded)
│
├── output/
│   ├── flights.csv          # Collected flight data
│   └── flights.xlsx         # Excel output
│
├── config.py                # Project configuration
├── flights_collector.py     # Flight data collection logic
├── main.py                  # Main execution file
├── routes.csv               # Flight routes
├── requirements.txt         # Python dependencies
├── .gitignore               # Ignored files
└── README.md                # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shiva9063/live_flights_data_collection.git
```

### 2. Navigate to the project directory

```bash
cd live_flights_data_collection
```

### 3. Create a virtual environment

```bash
python -m venv flightsvenv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
.\flightsvenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Configuration

This project uses SerpApi to access Google Flights search results.

1. Create an account at [SerpApi](https://serpapi.com/).
2. Obtain your API key.
3. Configure your API key in the project configuration.

**Security:** Never upload your API key or `.env` file to GitHub.

## ▶️ How to Run

Execute the main Python file:

```bash
python main.py
```

The project will start collecting flight information for the configured routes.

## 📊 Output

The collected flight information is stored in the `output/` directory.

| File | Description |
|---|---|
| `flights.csv` | Flight data in CSV format |
| `flights.xlsx` | Flight data in Excel format |

These files can be used for further data analysis and visualization.

## 🔮 Future Improvements

- Schedule automatic flight data collection.
- Add more domestic and international routes.
- Build a flight price comparison dashboard.
- Perform flight price trend analysis.
- Integrate data visualization using Power BI or Streamlit.

## 👨‍💻 Author

**Shiva Kumar Neerati**

- GitHub: [@shiva9063](https://github.com/shiva9063)

---

⭐ If you find this project useful, consider giving it a star on GitHub.