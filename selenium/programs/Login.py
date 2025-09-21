from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

# different types of Xpath for required elements
xpth_products = "//div[text()='Products']"
xpth_username = "//input[@placeholder='Username']"
xpth_password = "//input[contains(@id,'passw')]"
xpth_submit = "//input[@type='submit' and @value='LOGIN']"
xpth_username2 = "(//input[@type='submit']/preceding-sibling::input)[1]"
xpth_password2 = "(//input[@type='text']/following-sibling::input)[1]"
xpth_submit2 = "(//form/child::input)[3]"

class Login:
    def __init__(self,username,password,submit):
        self.username = username
        self.password = password
        self.submit = submit


    def test_login(self):
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.get("https://www.saucedemo.com/v1/")
        driver.maximize_window()
        time.sleep(2)

        user_name = driver.find_element(By.XPATH, self.username)
        user_name.send_keys("standard_user")
        time.sleep(2)
        password_element = driver.find_element(By.XPATH, self.password)
        password_element.send_keys("secret_sauce")
        time.sleep(2)
        driver.find_element(By.XPATH, self.submit).click()
        time.sleep(5)
        actual_result = driver.find_element(By.XPATH, xpth_products).text

        assert "Products" in actual_result, "Not found"
        print(f"Test Case Passed for {actual_result}")

        driver.close()

ob=Login(xpth_username,xpth_password,xpth_submit)
#ob.test_login()

ob2=Login(xpth_username2,xpth_password2,xpth_submit2)
ob2.test_login()