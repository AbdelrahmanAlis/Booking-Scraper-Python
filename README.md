# Booking.com Scraper & Data Extractor 🏨

A professional Python-based web scraper built with **Selenium** and **Pandas** to automate hotel search and data extraction from Booking.com.

## 🚀 Features
- **Dynamic Search:** Handles location, dates, and number of guests (including children ages).
- **Auto-Filtering:** Automatically applies star-rating filters.
- **Smart Loading:** Handles "Load More" buttons and infinite scrolling to capture all results.
- **Data Storage:** Exports scraped data (Hotel Name, Distance, Price) into a clean **CSV** file using Pandas.
- **Robustness:** Includes error handling for dynamic web elements and pop-ups.

Tech Stack
- Language: Python
- Automation: Selenium WebDriver
- Data Handling: Pandas
- Pattern: Object-Oriented Programming (OOP)

How to use
1. Clone the repository.
2. Install requirements: `pip install -r requirements.txt`.
3. Run `python main.py`.

Output Example
The results are saved in `booking_results.csv` with the following columns:
- `name`: Hotel Name
- `distance_from_downtown`: Distance from the city center
- `price`: Price in the selected currency