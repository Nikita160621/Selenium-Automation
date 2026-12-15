from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.amazon.in")
driver.maximize_window()

time.sleep(2)

# search box
driver.find_element(By.XPATH, "//input[@id='twotabsearchtextbox']").send_keys("iphone")

# search button
driver.find_element(By.XPATH, "//input[@id='nav-search-submit-button']").click()

time.sleep(5)

list = driver.find_elements(By.XPATH,"//span[@class='a-size-medium a-color-base']")

#00 Products found
print(str(len(list)) + 'products found')

for i in list:

    print(i.text)

driver.quit()
