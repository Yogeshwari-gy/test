from selenium.webdriver.common.by import By

class RegisterPage:
    def __init__(self,driver):
        self.driver=driver
        self.click=(By.XPATH, "//a[@href='register.php']")
        self.fname_field= (By.ID,'firstname')
        self.lname_field = (By.ID,'lastname')
        self.username_field = (By.ID,'username')
        self.password=(By.ID,'password')
        self.submit=(By.XPATH,"//input[@type='submit']")

    def click_cli(self):
        self.driver.find_element(*self.click).click()
    def first_name(self,fname):
        self.driver.find_element(*self.fname_field).send_keys("Test")

    def last_name(self,lname):
        self.driver.find_element(*self.lname_field).send_keys("User")
    def username(self,username):
        self.driver.find_element(*self.username_field).send_keys(username)
    def pwd(self,password):
        self.driver.find_element(*self.password).send_keys(password)
    def click_submit(self):
        self.driver.find_element(*self.submit).click()

    def register(self,fname,lname,username,password):
        self.click_cli()
        self.first_name(fname)
        self.last_name(lname)
        self.username(username)
        self.pwd(password)
        self.click_submit()




