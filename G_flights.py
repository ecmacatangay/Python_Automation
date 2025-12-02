from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

#Keep Chrome Browser Open
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
google_form_link = 'https://docs.google.com/forms/d/e/1FAIpQLSfBJqUK0t0D2skAfQX_l1_Kup2BK7mFyv6W5TM5DzCUNgZWpw/viewform'

# Example with Chrome
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://appbrewery.github.io/Zillow-Clone/")
driver.set_page_load_timeout(30)
wait = WebDriverWait(driver, 10)
price_field = driver.find_elements(By.CLASS_NAME,value='PropertyCardWrapper__StyledPriceLine')
address_field = driver.find_elements(By.CSS_SELECTOR,value='address')
link_field = driver.find_elements(By.CSS_SELECTOR,value='div.StyledPropertyCardDataWrapper a')
price_collections = []
address_collections = []
link_collections = []
listings = {}

for price in price_field:
   price_collections.append(price.text)

for address in address_field:
    address_collections.append(address.text)

for link in link_field:
    href = link.get_attribute("href")
    link_collections.append(href)

driver.execute_script("window.open('https://docs.google.com/forms/d/e/1FAIpQLSfBJqUK0t0D2skAfQX_l1_Kup2BK7mFyv6W5TM5DzCUNgZWpw/viewform', '_blank');")
driver.switch_to.window(driver.window_handles[-1])
#time.sleep(2)
# form_first_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div[2]/textarea')
# form_second_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea')
# form_third_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div[2]/textarea')
# btn_submit_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
 
for i in range(len(price_collections)):
   # time.sleep(5)
   # driver.get("https://docs.google.com/forms/d/e/1FAIpQLSfBJqUK0t0D2skAfQX_l1_Kup2BK7mFyv6W5TM5DzCUNgZWpw/viewform")
#     form_first_field = WebDriverWait(driver, 10).until(
#     EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div[2]/textarea"))
# )
#     form_second_field = WebDriverWait(driver, 10).until(
#     EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea"))
# )
#     form_third_field = WebDriverWait(driver, 10).until(
#     EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div[2]/textarea"))
# )

    form_first_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div[2]/textarea')
    form_second_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea')
    form_third_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div[2]/textarea')
    btn_submit_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    #print(price_collections[i])
    form_first_field.send_keys(price_collections[i])
    form_second_field.send_keys(address_collections[i])
    form_third_field.send_keys(link_collections[i])
    
    # # Wait until the element is visible and clickable
    # btn_submit_field = wait.until(
    #     EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div/span/span'))
    # )
# Now safely interact
    btn_submit_field.click()
    time.sleep(1)
    btn_back = driver.find_element(By.XPATH,value='/html/body/div[1]/div[2]/div[1]/div/div[4]/a')
    btn_back.click()
    # driver.back()

    #WebDriverWait(driver,10).until(EC.visibility_of_element_located(By.CLASS_NAME,value="F9yp7eikZYwfLgNcQe"))
    


    


# Open a new tab
#driver.execute_script("window.open('https://docs.google.com/forms/d/e/1FAIpQLSfBJqUK0t0D2skAfQX_l1_Kup2BK7mFyv6W5TM5DzCUNgZWpw/viewform', '_blank');")
# Switch to the new tab (last one in the list)
#driver.switch_to.window(driver.window_handles[-1])
#form_first_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div[2]/textarea')
# form_second_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea')
# form_third_field = driver.find_element(By.XPATH,value='/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div[2]/textarea')
# form_first_field.send_keys('ersonpogi')
# form_second_field.send_keys('SECOND FIELD')
# form_third_field.send_keys('THIRD FIELD')

