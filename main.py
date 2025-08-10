import streamlit as st
from page import Page
from constants import DIVAR_ADDRESS,PROVINCES,CHROME_DRIVER_PATH
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from getting_cities import run
from parse import parse_with_ollama

options = webdriver.ChromeOptions()

if 'driver' not in st.session_state :
    st.session_state.driver = webdriver.Chrome(service = Service(CHROME_DRIVER_PATH), options = options)
driver = st.session_state.driver

if 'page_state' not in st.session_state :
    st.session_state.page_state ='home'

st.title("House Price Extracter")
if st.session_state.page_state == 'home' :
    
    if 'divar_main_page' not in st.session_state :
        st.session_state.divar_main_page = Page(driver, DIVAR_ADDRESS)
    st.session_state.divar_main_page.area()
    st.session_state.page_state = 'area'


def select_click_province(driver, province) :
    st.session_state.province = province
    st.session_state.divar_main_page.click_province(province)
    st.session_state.page_state = 'province'

def select_click_city(driver, city) :
    st.session_state.divar_main_page.click_city_checkbox(city)
    st.session_state.page_state = 'city'



province = st.selectbox("استان مورد نظر خود را انتخاب کنید", PROVINCES)
if st.session_state.page_state == 'area' and province != "-- انتخاب استان--" :
    select_click_province(driver, province)
        
if st.session_state.page_state == 'province' :        
    if 'city' not in st.session_state :
        st.session_state.cities = run(st.session_state.driver, st.session_state.province)  
    city = st.selectbox("شهر مورد نظر را انتخاب کنید", st.session_state.cities, key = 'city')
    if city != "--انتخاب شهر--" :
        select_click_city(driver,city) 


rent_buy = st.radio("", ["نوع معامله", "اجارهٔ مسکونی", "فروش مسکونی"])
if st.session_state.page_state == 'city'  :

    if rent_buy != "نوع معامله" :
        st.session_state.rent_buy = rent_buy
        st.session_state.page_state = 'rent_buy'
        st.session_state.divar_main_page.click_rent_buy(rent_buy)

if st.session_state.page_state == 'rent_buy' :
    st.session_state.dom_content = st.session_state.divar_main_page.scrape() 
    st.session_state.dom_chuncks = st.session_state.divar_main_page.create_dom_chuncks(st.session_state.dom_content) 
    with st.expander("View DOM Content") :
        st.write(st.session_state.dom_content)
    st.session_state.parse_description = st.text_area("به دنبال خانه با چه ویژگی هایی هستید؟(متراژ، محله و .... )")
    if st.button("Parse Content"):
        parsed_content = parse_with_ollama(st.session_state.dom_chuncks, st.session_state.parse_description)
        st.write(parsed_content)


if st.button("بستن مرورگر"):
    driver.quit()
    del st.session_state.driver
