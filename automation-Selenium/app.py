from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time 

driver=webdriver.Chrome()

try: 

    #open google 
    driver.get("https://www.google.com")
    #accept cookies 
    try:
        agree_button=driver.find_element(By.ID,A8SBwf)
        agree_button.click()
    except:
        pass
    
    search_box=driver.find_element(By.NAME,"q")
    search_box.send_keys("Selenium ")
    search_box.send_keys(Keys.RETURN)

    time.sleep(2)

    # grab the css selectors 
    results=driver.find_elements(By.CSS_SELECTOR,'h3')
    print('Print top results')
    #iterate through them 


finally:
    time.sleep(2)
    driver.quit()