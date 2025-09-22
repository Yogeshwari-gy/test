
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class RegistrationPage:
    def __init__(self,driver):

        self.driver= driver
        self.username_field = (By.ID, "name")
        self.email_field = (By.NAME, "email")
        self.radio_button = (By.XPATH,"//input[@name='gender']")
        self.mobile_field = (By.NAME, "mobile")
        self.dob_field =(By.ID,"dob")
        self.sub_field = (By.ID,"subjects")
        self.hobby_field= (By.ID,"hobbies")
        self.pic_field = (By.ID,"picture")
        self.addr_field = (By.XPATH,"//textarea[@placeholder='Currend Address']")
        self.country_dropdown = (By.ID, "state")
        self.login_button = (By.XPATH,"//input[@type='submit']")


    def enter_username(self, username):
        self.driver.find_element(*self.username_field).send_keys(username)

    def enter_password(self, email):
        self.driver.find_element(*self.email_field).send_keys(email)

    def click_login(self):
        self.driver.find_element(*self.radio_button).click()

    def enter_mobile(self, mobile):
        self.driver.find_element(*self.mobile_field).send_keys(mobile)

    def enter_dob(self, dob):
        self.driver.find_element(*self.dob_field).send_keys(dob)
    def enter_sub(self, sub):
        self.driver.find_element(*self.sub_field).send_keys(sub)

    def click_hobby(self):
        self.driver.find_element(*self.hobby_field).click()
    def click_pic(self,pic):
        self.driver.find_element(*self.pic_field).send_keys(pic)
    def enter_addr(self,addr):
        self.driver.find_element(*self.addr_field).send_keys(addr)

    def select_country_by_value(self, country_name):
        select_element = self.driver.find_element(*self.country_dropdown)
        select = Select(select_element)
        select.select_by_value(country_name)

    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
    # def click_submit(self):
    #     self.driver.find_element(*self.login_button).click()

    def login(self, username, email, mobile,dob):
        self.enter_username(username)
        self.enter_password(email)
        self.click_login()
        self.enter_mobile(mobile)
        self.enter_dob(dob)

    def subject(self,sub,pic,addr):
        self.enter_sub(sub)
        self.click_hobby()
        self.click_pic(pic)
        self.enter_addr(addr)
    def state(self,state):
        self.select_country_by_value(state)

    def click_submit(self):
        button = self.wait_for_element(self.login_button)
        self.scroll_into_view(button)
        button.click()
