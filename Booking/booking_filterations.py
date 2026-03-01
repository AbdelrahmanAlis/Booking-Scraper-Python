#for filterations after we get result page
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
class Booking_Filterations :

    def __init__(self, driver:WebDriver):
        self.driver = driver

    
    def apply_star_rating(self, *stars):
        for star in stars:
            self.driver.find_element(By.CSS_SELECTOR, f"input[name='class={star}']").click()