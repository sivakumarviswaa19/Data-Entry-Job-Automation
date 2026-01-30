import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
web="https://appbrewery.github.io/Zillow-Clone/"
GOOGLE_FORM="https://docs.google.com/forms/d/e/1FAIpQLSe8UWglz5x41LtkCSnUAYPjXyBrnpTFzrf9Gw0rlcHegWtTLw/viewform?usp=publish-editor"

#Beautiful Soup Web scraping
response=requests.get(url=web)
soup=BeautifulSoup(response.content,"html.parser")
links=soup.find_all("a",class_="property-card-link")
link=[]
prices=[]
for i in links:
    link.append(i.get("href"))
price=soup.find_all("span",class_="PropertyCardWrapper__StyledPriceLine")
for j in price:
    a=j.text
    prices.append(a[:6])

addresses = soup.find_all("address", {"data-test": "property-card-addr"})
addr=[]
for add in addresses:
    addr.append(add.get_text(strip=True))

#Selenium Auto fill google form

driver = webdriver.Chrome()
driver.get(GOOGLE_FORM)
for k in range(len(link)):
    time.sleep(2)
    q1=driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    q2=driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    q3=driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
    q1.send_keys(addr[k])
    q2.send_keys(prices[k])
    q3.send_keys(link[k])
    submit_btn = driver.find_element(By.XPATH, '//span[text()="Submit"]')
    submit_btn.click()
    time.sleep(2)

    driver.get(GOOGLE_FORM)
    time.sleep(2)

print(addr)
print(prices)
print(link)