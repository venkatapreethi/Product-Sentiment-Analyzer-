from selenium import webdriver
from bs4 import BeautifulSoup
import time

def get_reviews(product):

    try:

        url = f"https://www.amazon.in/s?k={product}"

        driver = webdriver.Chrome()
        driver.get(url)

        time.sleep(3)

        soup = BeautifulSoup(driver.page_source, "html.parser")

        reviews = []

        spans = soup.find_all("span")

        for s in spans:
            text = s.get_text().strip()

            if len(text) > 40:
                reviews.append(text)

        driver.quit()

        if len(reviews) == 0:
            raise Exception("No reviews scraped")

        return reviews[:10]

    except:

        print("Scraping failed. Using demo reviews.")

        return [
            f"{product} is amazing phone",
            f"{product} battery is bad",
            f"{product} camera quality is good",
            f"{product} performance is excellent",
            f"{product} is not worth price",
            f"{product} display is beautiful"
        ]