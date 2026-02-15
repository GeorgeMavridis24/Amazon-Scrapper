import requests
from bs4 import BeautifulSoup
import smtplib

# --- STOIXEIA ---
YOUR_EMAIL = "YOUR EMAIL"
YOUR_PASSWORD = "YOUR PASSWORD"
url = "YOUR AMAZON PRODUCT URL"
target_price = 00.00

Headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Referer": "https://www.google.com/"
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

        # Προσπάθεια εύρεσης με διάφορα πιθανά class names της Amazon
        price_element = soup.find(class_="a-price-whole")
        
        if price_element is None:
            price_element = soup.find(id="priceblock_ourprice")
        
        if price_element is None:
            price_element = soup.find(id="kindle-price")

        # Έλεγχος αν βρέθηκε η τιμή
        if price_element:
            price_text = price_element.get_text().replace('.', '').replace(',', '').strip()
            price = float(price_text)
            
            print(f"Trexousa Timi: {price}")
            print(f"Stoxos: {target_price}")

            if price <= target_price:
                print("EUKAIRIA! H timi epese!")
                send_email(price_text, url)
            else:
                print("H timi einai akoma ypsili")
        else:
            print("Provlima: Den vrethike i timi sti selida. Isos i Amazon mplokare to request.")
            # Εκτύπωση του τίτλου της σελίδας για επιβεβαίωση (π.χ. αν λέει 'Robot Check')
            if soup.title:
                print(f"Page Title: {soup.title.string}")

    except Exception as e: 
        print(f"Provlima kata to scraping: {e}")


check_price(url, target_price)