from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.wikipedia.org")
search_box = driver.find_element(By.ID, "searchInput")
search_box.send_keys("Python (programming language)")
search_box.send_keys(Keys.RETURN)
time.sleep(2)
summary = driver.find_element(By.CSS_SELECTOR, "p:not(.mw-empty-elt)").text
print("Summary:", summary[:200] + "...")
driver.quit()
