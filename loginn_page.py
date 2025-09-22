from selenium.webdriver.common.by import By

class LoginnPage:
    def __init__(self,driver):
        self.driver=driver
        self.click=(By.XPATH, "//a[@href='login.php']")
        self.email_field= (By.ID,'email')
        self.pass_field = (By.ID,'password')
        self.newuser = (By.XPATH,"//a[contains(text(),'New User')]")
    def click_cli(self):
        self.driver.find_element(*self.click).click()

    def enter_email(self,email):
        self.driver.find_element(*self.email_field).send_keys(email)
    def enter_password(self, password):
        self.driver.find_element(*self.pass_field).send_keys(password)
    def click_newuser(self):
        self.driver.find_element(*self.newuser).click()

    def loginn(self,email,password):
        self.click_cli()
        self.enter_email(email)
        self.enter_password(password)
        self.click_newuser()
