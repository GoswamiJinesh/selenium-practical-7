from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Step 1: Open Chrome browser
driver = webdriver.Chrome()

# Step 2: Open YouTube
driver.get("https://www.youtube.com")

# Step 3: Wait for page to load
time.sleep(2)

# Step 4: Maximize window
driver.maximize_window()

# Step 5: Locate search box and enter text
search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("open source software")

# Step 6: Press Enter to search
search_box.send_keys(Keys.RETURN)

# Step 7: Wait to view results
time.sleep(5)

# Step 8: Close browser
driver.quit()