from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

def test_login_invalid_credentials():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    try:
        driver.get("https://the-internet.herokuapp.com/login")

        driver.find_element(By.ID, "username").send_keys("wrong_user")
        driver.find_element(By.ID, "password").send_keys("wrong_pass")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        message = driver.find_element(By.ID, "flash").text
        assert "Your username is invalid!" in message
    finally:
        driver.quit()
def test_login_valid_credentials():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://the-internet.herokuapp.com/login")

        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        message = driver.find_element(By.ID, "flash").text
        assert "You logged into a secure area!" in message
        assert "/secure" in driver.current_url
    finally:
        driver.quit()
def test_login_valid_credentials():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://the-internet.herokuapp.com/login")

        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        message = driver.find_element(By.ID, "flash").text
        assert "You logged into a secure area!" in message
        assert "/secure" in driver.current_url
    finally:
        driver.quit()
