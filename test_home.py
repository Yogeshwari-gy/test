import unittest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from Pages.home_page import Homepage
import time


class test_sauce(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.get("https://sauce-demo.myshopify.com/")
        cls.driver.maximize_window()
        time.sleep(1)

    def test_home(self):
        home = Homepage(self.driver)
        time.sleep(10)
        home.home_page("tops","Wrap in a gift box","test@gmail.com","User","demo","ABC","Chennai","1234567890")

        time.sleep(10)
        #
        # try:
        #     print("Calling get_all_product_names()")
        #     product_names = home.get_all_product_names()
        # except TimeoutException as e:
        #     print("Timeout: Product names could not be retrieved:", e)
        #     product_names = []
        #
        # print("Products found:", product_names)
        #
        # home.click_cart_open()
        # home.click_remove()
        # home.click_size(size='value')  # Make sure 'value' is a valid option
        #
        # home.enter_qty(qty='value')



    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()


if __name__ == "__main__":
    unittest.main()
