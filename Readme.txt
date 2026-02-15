Amazon Price Tracker

I wrote this simple Python script to track product prices on Amazon. I needed it to notify me when a specific laptop RAM stick dropped below my budget.

It uses BeautifulSoup to scrape the price and smtplib to send an email notification via Gmail.

Dependencies:
- Python 3
- requests
- beautifulsoup4

Setup:

1. Clone the repo or download the script.

2. Install the necessary libraries:
   pip install requests beautifulsoup4

3. Configuration:
   Open the script and change the following variables at the top:
   - URL: The link to the product you want to track.
   - TARGET_PRICE: The price you are waiting for.
   - YOUR_EMAIL: Your Gmail address.
   - YOUR_PASSWORD: Your Google App Password (generate one in your Google Account Security settings).

4. Run the script:
   python amazon_tracker.py

Notes:
- You need to enable 2-Step Verification on Google to generate an App Password.
- The script uses a User-Agent header to avoid being blocked by Amazon.

To-Do:
- Add support for checking multiple URLs at once.
- Create a log file to save price history.