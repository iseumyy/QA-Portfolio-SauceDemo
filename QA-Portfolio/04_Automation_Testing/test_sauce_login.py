from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("standard_user", "secret_sauce", "Products"),
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("locked_out_user", "secret_sauce", "locked out"),
    ]
)
def test_login_data_driven(username, password, expected):
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.ID, "login-button").click()

        if expected == "Products":
            result = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(
                    (By.CLASS_NAME, "title")
                )
            ).text
        else:
            result = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "[data-test='error']")
                )
            ).text

        assert expected in result

        screenshot_name = (
            f"evidence_{username}_{expected.replace(' ', '_')}.png"
        )
        
        driver.save_screenshot(screenshot_name)
        print(f"Evidence saved: {screenshot_name}")
    
    finally:
        driver.quit()

