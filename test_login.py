from selenium import webdriver
from Pages.login_page import LoginPage
from Pages.dashboard_page import DashboardPage
import time

def test_valid_login():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()
    time.sleep(10)

    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")

    time.sleep(3)  # use WebDriverWait for real scenarios
    dashboard_page = DashboardPage(driver)
    assert dashboard_page.is_dashboard_displayed, "Dashboard is not visible after login"

    print("Test Passed: Dashboard is displayed.")
    driver.quit()
