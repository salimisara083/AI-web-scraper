from constants import CHROME_DRIVER_PATH
from selenium.webdriver.chrome.service import Service
from selenium import webdriver



def initiate_driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service = Service(CHROME_DRIVER_PATH), options = options)
    return driver   
