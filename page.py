from constants import CHROME_DRIVER_PATH
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import time
from bs4 import BeautifulSoup
import pandas as pd



class Page :
    def __init__(self, driver, page_address) :
        self.driver = driver
        self.page_address = page_address
        self.initalizing_page()
    
    def initalizing_page(self) :
        self.page = self.driver.get(self.page_address)
        #time.sleep(5)

    def area(self) :

        try: #clicking the "کل ایران" button
            # Optional: wait until the navbar is present
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "nav-bar"))
            )
            
            # Then wait until the button is clickable
            button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "#app > header > nav > div.kt-rich-tooltip__trigger > button"))
            )
            #button = self.driver.find_element(By.CSS_SELECTOR, "#app > header > nav > div.kt-rich-tooltip__trigger > button")
            # Scroll into view in case something is overlaying it
            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
            time.sleep(0.5)  # Give some time to settle
            self.driver.execute_script("arguments[0].click();", button)

        except (TimeoutException, ElementClickInterceptedException) as e:
            print("First click attempt failed, retrying after short wait...")

            # Retry once more after a short wait
            time.sleep(2)

            try:
                button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.nav-bar__city-button""#app > header > nav > div.kt-rich-tooltip__trigger > button"))
                )
                #button = self.driver.find_element(By.CSS_SELECTOR, "#app > header > nav > div.kt-rich-tooltip__trigger > button")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", button)
            except Exception as final_error:
                print(self.driver.page_source)
                raise final_error
            


        try : # clicking on "حذف همه " button
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section"))
            )

            button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > header > button"))
            )
            #button = self.driver.find_element(By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > header > button")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
            time.sleep(0.5)
            self.driver.execute_script("arguments[0].click();", button)
        
        except (TimeoutException, ElementClickInterceptedException) :
            print("First try failed, trying one more time...")
            time.sleep(2)

            try :
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section"))
                )

                button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > header > button"))
                )

                #button = self.driver.find_element(By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > header > button")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", button)
            except Exception as final_error :
                print(self.driver.page_source)
                raise final_error
        

    def click_province(self, text) :
        try :
            element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//div[@class='kt-selector-row__start'][.//p[normalize-space(text())='{text}']]"))
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.driver.execute_script("arguments[0].click();", element)
            time.sleep(3)

        except (TimeoutException, ElementClickInterceptedException) as e:
            try :
                element = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH,f"//div[@class='kt-selector-row__start'][.//p[normalize-space(text())='{text}']]"))
                )
                self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                self.driver.execute_script("arguments[0].click();", element)
                time.sleep(3)
            except (TimeoutException, ElementClickInterceptedException) as final_error:
                raise final_error
            
    def click_city_checkbox(self,city_name):
        container_xpath = f"//div[@role='listitem' and .//p[normalize-space(text())='{city_name}']]"

        try :
            container = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, container_xpath))
            )

            checkbox = container.find_element(By.XPATH, ".//input[@type='checkbox']")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", checkbox)
            
            time.sleep(3)
        
        except (TimeoutException, ElementClickInterceptedException) as e:
            try :
                container = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, container_xpath))
                )

                checkbox = container.find_element(By.XPATH, ".//input[@type='checkbox']")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)
                time.sleep(1)
                self.driver.execute_script("arguments[0].click();", checkbox)
                
            except (TimeoutException, ElementClickInterceptedException) as final_error:
                raise final_error
            

        try : # clicking on "تاِئید " button
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > footer > div > button.kt-button.kt-button--primary"))
            )

            button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > footer > div > button.kt-button.kt-button--primary"))
            )
            #button = self.driver.find_element(By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > header > button")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
            time.sleep(0.5)
            self.driver.execute_script("arguments[0].click();", button)
        
        except (TimeoutException, ElementClickInterceptedException) :
            print("First try failed, trying one more time...")
            time.sleep(2)

            try :
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > footer > div > button.kt-button.kt-button--primary"))
                )

                button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > footer > div > button.kt-button.kt-button--primary"))
                )

                #button = self.driver.find_element(By.CSS_SELECTOR, "body > div.kt-dimmer.kt-dimmer--darker.kt-dimmer--open > div > section > header > button")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", button)
            except Exception as final_error :
                #print(self.driver.page_source)
                raise final_error
        
    def click_rent_buy(self, rent_buy) :
        try :
            button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, f"(//ul[@class='kt-accordion']/li[@class='kt-accordion-item']/a[normalize-space(text())='{rent_buy}'])[1]"))
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
            time.sleep(0.5)
            self.driver.execute_script("arguments[0].click();", button)
        except (TimeoutException, ElementClickInterceptedException) :
            print("First try failed, trying one more time...")
            time.sleep(2)
            try :
                button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, f"(//ul[@class='kt-accordion']/li[@class='kt-accordion-item']/a[normalize-space(text())='{rent_buy}'])[1]"))
                )
                self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", button)
            except Exception as final_error :
                #print(self.driver.page_source)
                raise final_error
        
    def scrape(self) :
        self.page_source = self.driver.page_source
        soup = BeautifulSoup(self.page_source, 'html.parser')
        
        """for tag in soup(['script', 'style']):
            tag.decompose()

        for tag in soup.find_all(href=True):
            tag.append(f" [{tag['href']}]")

        cleaned_content = soup.get_text(separator = '\n')
        cleaned_content = '\n'.join(
            line.strip() for line in cleaned_content.splitlines() if line.strip()
            )
        print(type(cleaned_content))"""


        """results = []
        for a_tag in soup.find_all("a", class_="kt-post-card__action"):
            href = a_tag.get("href")

            title_tag = a_tag.find("h2", class_="kt-post-card__title")
            title = title_tag.get_text(strip=True) if title_tag else None

            price_tag = a_tag.find("div", class_="kt-post-card__description")
            price = price_tag.get_text(strip=True) if price_tag else None

            location_tag = a_tag.find("span", class_="kt-post-card__bottom-description")
            location = location_tag.get_text(strip=True) if location_tag else None

            results.append({
                "href": href,
                "title": title,
                "price": price,
                "location": location
            })"""
            
        WebDriverWait(self.driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.kt-post-card__action"))
         )

        post_links = self.driver.find_elements(By.CSS_SELECTOR, "a.kt-post-card__action")

        results = {}
        for post in post_links:
            href = post.get_attribute("href")
            title = post.find_element(By.CSS_SELECTOR, "h2.kt-post-card__title").text
            price = [price.text for price in post.find_elements(By.CSS_SELECTOR, "div.kt-post-card__description")]
            if not results :
                if len(price) == 2 :
                    deposit_price = price[0]
                    rental_price = price[1]
                    results['deposit_price'] = [deposit_price]
                    results['rental_price'] = [rental_price]
                elif len(price) == len(title) :
                    results['sele_price'] = [price]
                
                results['title'] = [title]
                results['href'] = [href]

        
            else :
                if len(price) == 2 :
                    deposit_price = price[1]
                    rental_price = price[0]
                    results['deposit_price'].append(deposit_price)
                    results['rental_price'].append(rental_price)
                elif len(price) == len(title) :
                    results['sele_price'].append(price)
                

                results['title'].append(title)
                results['href'].append(href)

        df = pd.DataFrame(results)
        df.to_csv('output.csv', index=False)
        df_str = "\n".join(df.astype(str).values.flatten())
        return df_str

    def create_dom_chuncks(self, dom_content, max_length = 600) :
        return [
            dom_content[i: i + max_length] for i in range(0, len(dom_content), max_length)
        ]