import requests
from bs4 import BeautifulSoup
import smtplib

# --- STOIXEIA ---
YOUR_EMAIL = "YOUR EMAIL"
YOUR_PASSWORD = "YOUR PASSWORD"
url = "YOUR URL"
target_price = 50.00

Headers = {
    "User-Agent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/74.0.3729.169 Safari/537.36',
    "Accept-Language": "en-US,en;q=0.9"
}


def send_email(price_text, url):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.ehlo()
        
        server.login(YOUR_EMAIL, YOUR_PASSWORD)

        subject = f"H timi einai {price_text} EUR!"
        body = f"Des to proion edo: {url}"
        msg = f"Subject: {subject}\n\n{body}"

        server.sendmail(YOUR_EMAIL, YOUR_EMAIL, msg)
        print("To email stalthike epityxws!")
        
        server.quit()
    except Exception as e:
        print(f"Provlima me to email: {e}")


def check_price(url, target_price):
    try:
        page = requests.get(url, headers=Headers)
        soup = BeautifulSoup(page.content, "html.parser")

    
        price_text = soup.find(class_="a-price-whole").get_text().replace('.', '').replace(',', '')
        price = float(price_text)

        print(f"Trexousa Timi: {price}")
        print(f"Stoxos: {target_price}")

     
        if price <= target_price:
            print("EUKAIRIA! H timi epese!")
            send_email(price_text, url)
        else:
            print("H timi einai akoma ypsili")

    except Exception as e: 
        print(f"Provlima kata to scraping: {e}")


check_price(url, target_price)