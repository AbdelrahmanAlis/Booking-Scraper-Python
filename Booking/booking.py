from selenium import webdriver
from selenium.webdriver.common.by import By
import Booking.constants as const
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from Booking.booking_filterations import Booking_Filterations
from selenium.webdriver.common.keys import Keys
import pandas as pd
import time

class Booking(webdriver.Chrome):
    def __init__(self, tear_down=True):
        self.tear_down = tear_down
        super(Booking, self).__init__()
        self.maximize_window()
        self.implicitly_wait(30)
        
    
    def __exit__(self, exc_type, exc, traceback):
        if self.tear_down:
            self.quit()

    def land_first_page(self):
        self.get(const.BASE_URL)

        try:
            # Wait up to 10 seconds for the element with ID 'myDynamicElement' to be present
            add_button = WebDriverWait(self, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR,
                                                "button[aria-label='Dismiss sign-in info.']"))
                )
            # Perform actions on the element
            add_button.click()
        except:
             pass



    
    def change_currency(self, currency='EGY'):

        #open currency list
        currency_button = self.find_element(
            By.CSS_SELECTOR,
            'span:nth-child(1) > button')
        currency_button.click()

        #choose wanted cuurecny
        try:
            selected_currency = WebDriverWait(self, 10).until(
                EC.element_to_be_clickable((
                    By.XPATH,
                    f"//button[@data-testid='selection-item' and .//div[normalize-space()='{currency}']]"
                ))       
            )          
            selected_currency.click()
        except:
            self.__exit__()


    def place_to_go(self, dest):
        search_field = self.find_element(By.CSS_SELECTOR, "input[name='ss']")
        search_field.send_keys(f'{dest}')
        time.sleep(2)
        search_field.send_keys(Keys.ARROW_DOWN)
        search_field.send_keys(Keys.ENTER)


    def check_in_out(self, checkIndate, checkOndate):

            check_in_date = WebDriverWait(self, 25).until(
                EC.element_to_be_clickable((
                By.XPATH,
                f"//span[@data-date='{checkIndate}']"
                ))
            )
            check_in_date.click()

            check_out_date = WebDriverWait(self, 25).until(
                EC.element_to_be_clickable((
                By.XPATH,
                f"//span[@data-date='{checkOndate}']"
                ))
            )
            check_out_date.click()

        
    def number_of_adults(self, adults_num, *childern_ages):

            search_filed = self.find_element(
                By.XPATH,
                "//button [@data-testid='occupancy-config']"
            )
            search_filed.click()

            incremeant_adult_button = self.find_element(
                By.XPATH,
                f"//label[text()='Adults']/ancestor::div[@class='e484bb5b7a']//div/button[2]"
            )
            for _ in range(adults_num-2):
                incremeant_adult_button.click()
            
            incremeant_child_button = self.find_element(
                By.XPATH,
                f"//label[text()='Children']/ancestor::div[@class='e484bb5b7a']//div/button[2]"
            )
            for age in childern_ages:
                incremeant_child_button.click()
                wait = WebDriverWait(self, 25)
                child_age = wait.until(
                    EC.presence_of_element_located((
                        By.XPATH,
                        f"(//select[contains(@aria-label,'Age of child')])[last()]"
                    ))
                )
                child_age.click()
                Select(child_age).select_by_visible_text(f'{age} years old')

            #Done after selecting 
            done_button = WebDriverWait(self, 25)
            done_button.until(
                EC.element_to_be_clickable((
                    By.XPATH,
                    f"//button[.//span[text()='Done']]"
                ))
            ).click()

    def search(self):

            search = self.find_element(
                By.XPATH,
                f"//button[.//span[text()='Search']]"
            )
            search.click()

                


            
    def apply_filterations(self, *stars):
        filter = Booking_Filterations(self)
        filter.apply_star_rating(*stars)



    def report_results(self):
        wait = WebDriverWait(self, 10)

        wait.until(
             EC.presence_of_element_located((
                  By.CSS_SELECTOR,
                  f"[data-testid='property-card']"
             ))
        )

        last_count = 0

        while True:
            hotels = self.find_elements(By.CSS_SELECTOR, "[data-testid='property-card']")
            current_count = len(hotels)

            print("Loaded:", current_count)

            # لو مفيش زيادة يبقى خلص
            if current_count == last_count:
                print("All results loaded")
                break

            last_count = current_count

            # انزل تحت
            self.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)  # استنى تحميل الدفعة الجديدة

            try:
                load_more = wait.until(
                    EC.element_to_be_clickable((
                        By.XPATH, "//button[contains(., 'Load more')]"
                    ))
                )
                load_more.click()
                print("Clicked Load More")
                time.sleep(3)
            except:
                print("No load more button found")

        Data = []
        for hotel in hotels:
             name = hotel.find_element(
                  By.CSS_SELECTOR,
                  f"[data-testid='title']"
             ).text
            

             distance = hotel.find_element(
                  By.CSS_SELECTOR,
                  f"[data-testid='distance']"
             ).text
             price = hotel.find_element(
                  By.CSS_SELECTOR,
                  f"[data-testid='price-and-discounted-price']"
             ).text
             hotel_dict = {
                 'name': name,
                 'distance_from_downtown': distance,
                 'price': price
            }
             Data.append(hotel_dict)
        df = pd.DataFrame(Data)
        df.to_csv('booking_results.csv', index=False, encoding='utf-8-sig')
            
        print(f"Saved {len(Data)} hotels to booking_results.csv")
