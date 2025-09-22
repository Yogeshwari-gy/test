import time

from selenium.common import TimeoutException, WebDriverException, ElementNotInteractableException
from selenium.webdriver.common.by import By
from selenium.webdriver import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Homepage:
    def __init__(self, driver):
        self.driver = driver
        self.about_us = (By.LINK_TEXT, 'About Us')
        self.login = (By.LINK_TEXT,'Log In')
        self.search = (By.ID,'search-field')
        self.product = (By.XPATH,"//img[@alt='Striped top']")
        self.add_to_cart = (By.ID,'add')
        self.cart = (By.LINK_TEXT,'My Cart ')
        self.catalog = (By.LINK_TEXT,'Catalog')
        self.category = (By.CSS_SELECTOR, '.product-grid')
        self.drawer= (By.XPATH,"//a[contains(text(),'My Cart ')]")
        self.remove = (By.LINK_TEXT,'Remove')
        self.checkout = (By.LINK_TEXT,'Check Out')
        self.shop = (By.LINK_TEXT,'Continue Shopping')
        self.new_item = (By.XPATH,"//h3[contains(text(),'Black heels')]")
        self.size = (By.ID,'product-select-option-0')
        self.note = (By.ID,'note')
        self.qty = (By.XPATH,"//div[@class='one columns quantity tr']/input[@type='text']")
        self.update = (By.ID,'update')
        self.check = (By.ID,'checkout')
        self.email = (By.ID,'email')
        self.first_name = (By.NAME,'firstName')
        self.last_name = (By.NAME,'lastName')
        self.company = (By.NAME, 'company')
        self.address = (By.ID,'shipping-address1')
        self.phone = (By.NAME,'phone')
        self.checkbox = (By.NAME,'save_shipping_information')

    def click_about_us(self):
        self.driver.find_element(*self.about_us).click()
    def click_login(self):
        self.driver.find_element(*self.login).click()

    def enter_search(self, search_term):
        wait = WebDriverWait(self.driver, 10)
        search_box = wait.until(EC.presence_of_element_located(self.search))
        search_box.send_keys(search_term + Keys.ENTER)

    def click_product(self):
        wait = WebDriverWait(self.driver, 10)
        product_element = wait.until(EC.element_to_be_clickable(self.product))
        product_element.click()
    def click_add_to_cart(self):
        wait = WebDriverWait(self.driver, 10)
        add_to_cart = wait.until(EC.element_to_be_clickable(self.add_to_cart))
        add_to_cart.click()
        time.sleep(10)
    def click_cart(self):
        self.driver.find_element(*self.cart).click()
    def click_catalog(self):
        wait = WebDriverWait(self.driver, 10)

        catalog = wait.until(EC.element_to_be_clickable(self.catalog))
        catalog.click()
        time.sleep(10)

    def get_all_product_names(self):
        wait = WebDriverWait(self.driver, 50)
        try:
            print("Waiting for product container...")

            # Wait for the container that holds product items
            container = wait.until(EC.visibility_of_element_located(self.category))
            print("Container is visible.")

            # CSS selector: use dot for class chaining (no space!)
            product_elements = container.find_elements(By.CSS_SELECTOR, '.four.columns')

            if not product_elements:
                print("Product container found, but no product elements inside.")
                self.driver.save_screenshot("debug_no_products.png")
                return []

            product_names = [el.text.strip() for el in product_elements if el.text.strip()]
            print("Found product names:", product_names)
            return product_names

        except TimeoutException as e:
            print("Timeout: Product container not found.")
            self.driver.save_screenshot("debug_no_container.png")
            return []

        except Exception as e:
            print("Unexpected error while getting product names:", e)
            self.driver.save_screenshot("debug_unexpected_error.png")
            raise

    def click_cart_open(self):
        wait = WebDriverWait(self.driver, 20)

        try:
            wait.until(EC.presence_of_element_located(self.drawer))
            wait.until(EC.visibility_of_element_located(self.drawer))
            element = wait.until(EC.element_to_be_clickable(self.drawer))
            element.click()
        except Exception as e:
            print("Failed to click cart drawer:", e)
            raise
        # wait = WebDriverWait(self.driver, 10)
        #
        # draw= wait.until(EC.element_to_be_clickable(self.drawer))
        # draw.click()
    def click_remove(self):
        wait = WebDriverWait(self.driver, 40)
        remove = wait.until(EC.visibility_of_element_located(self.remove))
        remove.click()
        time.sleep(10)


         # wait = WebDriverWait(self.driver, 10)
         # try:
         #    print("Waiting for 'Remove' button...")
         #    remove = wait.until(EC.presence_of_element_located(self.remove))
         #    wait.until(EC.element_to_be_clickable(self.remove)).click()
         #    print("'Remove' clicked.")
         # except TimeoutException:
         #    print("Remove button not found — maybe already clicked or not in cart.")
         # except Exception as e:
         #    print("Unexpected error while clicking remove:", e)

    def click_checkout(self):
        self.driver.find_element(*self.checkout).click()
        time.sleep(20)
    def click_shopping(self):
        # wait = WebDriverWait(self.driver, 20)
        # wait.until(EC.presence_of_element_located(self.shop))
        # wait.until(EC.element_to_be_clickable(self.shop)).click()
        self.driver.find_element(*self.shop).click()
        time.sleep(10)
    def click_newitem(self):
        self.driver.find_element(*self.new_item).click()
        time.sleep(5)

    def click_size(self,size):
        select_element = self.driver.find_element(*self.size)
        select = Select(select_element)
        select.select_by_value(size)
    def enter_note(self,note):
        self.driver.find_element(*self.note).send_keys(note)
        time.sleep(5)
    def enter_qty(self, qty):
        try:
            # Wait until the element is present in DOM and visible
            qty_elem = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.qty)
            )

            # Wait until it is clickable (can still fail if overlapped)
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(self.qty)
            )

            # Try clearing and sending keys
            qty_elem.clear()
            qty_elem.send_keys(str(qty))

        except ElementNotInteractableException as e:
            print(f"Element not interactable. Retrying with JS: {e}")

            try:
                # Use JS to set value if Selenium fails
                qty_elem = self.driver.find_element(*self.qty)
                self.driver.execute_script("arguments[0].value = arguments[1];", qty_elem, str(qty))
            except Exception as js_e:
                print(f"JS Fallback also failed: {js_e}")
                self.driver.save_screenshot("qty_js_error.png")
                raise

        except TimeoutException as e:
            print(f"Timeout waiting for quantity field: {e}")
            self.driver.save_screenshot("qty_timeout.png")
            raise

        except WebDriverException as e:
            print(f"WebDriver error: {e}")
            self.driver.save_screenshot("qty_webdriver_error.png")
            raise

        except Exception as e:
            print(f"Unexpected error while entering quantity: {e}")
            self.driver.save_screenshot("qty_unknown_error.png")
            raise

    def click_update(self):
        self.driver.find_element(*self.update).click()
        time.sleep(10)
    def click_check(self):
        self.driver.find_element(*self.check).click()
        time.sleep(10)
    def enter_email(self,email):
        wait = WebDriverWait(self.driver, 20)
        wait.until(EC.presence_of_element_located(self.email))
        self.driver.find_element(*self.email).send_keys(email)
        time.sleep(5)

    def enter_first_name(self,first_name):
        wait = WebDriverWait(self.driver, 20)
        wait.until(EC.presence_of_element_located(self.first_name))
        self.driver.find_element(*self.first_name).send_keys(first_name)

    def enter_last_name(self,last_name):
        wait = WebDriverWait(self.driver, 20)
        wait.until(EC.presence_of_element_located(self.last_name))
        self.driver.find_element(*self.last_name).send_keys(last_name)
    def enter_company(self,company):
        self.driver.find_element(*self.company).send_keys(company)
    def enter_address(self,address):
        self.driver.find_element(*self.address).send_keys(address)
        try:
            suggestions = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located((By.XPATH, "//li[@role='option']"))
            )

            # Loop through suggestions
            for suggestion in suggestions:
                text = suggestion.text
                print("Suggestion found:", text)

                if "International" in text:
                    suggestion.click()
                    print("Clicked suggestion:", text)
                    time.sleep(10)
                    break

        except Exception as e:
            print("Error handling suggestions:", e)
            self.driver.save_screenshot("suggestion_error.png")
    def enter_phone(self,phone):
        self.driver.find_element(*self.phone).send_keys(phone)
    def click_checkbox(self):
        self.driver.find_element(*self.checkbox).click()

    def home_page(self,search,note,email,first_name,last_name,company,address,phone):
        self.click_about_us()
        self.click_login()
        self.enter_search(search)
        self.click_product()
        self.click_add_to_cart()
        self.click_catalog()
        self.get_all_product_names()
        self.click_cart_open()
        self.click_remove()
        self.click_checkout()
        self.click_shopping()
        self.click_newitem()
        self.click_size(size='L')
        self.click_add_to_cart()
        self.click_checkout()
        self.enter_note(note)
        self.enter_qty(qty=4)
        self.click_update()
        self.click_check()
        self.enter_email(email)
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_company(company)
        self.enter_address(address)
        self.enter_phone(phone)


