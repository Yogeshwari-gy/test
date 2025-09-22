import unittest

from selenium import webdriver


from Pages.register_page import RegisterPage
from Pages.registration_page  import RegistrationPage
from Pages.loginn_page import LoginnPage

import time
class TestUserFlows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
        cls.driver.maximize_window()
        time.sleep(10)


    def test_valid_login(self):
        registration_page = RegistrationPage(self.driver)
        registration_page.login("user", "user@gmail.com", "0002838311","1222000")
        registration_page.subject("Python",r"C:\\Users\\Yogeshwari\\PyCharmMiscProject\\download.jpg","Chennai")
        registration_page.state("NCR")
        time.sleep(5)
        registration_page.click_submit()

    def test_logo(self):
        loginn_Page = LoginnPage(self.driver)

        loginn_Page.loginn("user@gmail.com","test123")

        register_page = RegisterPage(self.driver)
        time.sleep(5)
        register_page.register("test","user","test444","test26348")

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
if __name__ == "__main__":
        unittest.main()



