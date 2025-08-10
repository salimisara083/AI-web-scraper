from selenium.webdriver.common.by import By
from constants import DIVAR_ADDRESS, PROVINCES, CHROME_DRIVER_PATH
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from page import Page


def get_cities(driver):  
    city_elements = driver.find_elements(By.XPATH, "//p[@class='kt-control-row__title']")
    cities = ["--انتخاب شهر--"]
    for c in city_elements:
        cities.append(c.text.strip())
    return cities

def run(driver, province): 
    cities = get_cities(driver)
    return cities

