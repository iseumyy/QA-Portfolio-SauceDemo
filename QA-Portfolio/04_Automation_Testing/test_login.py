from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_valid():
    driver = webdriver.Chrome()

    try:
        # Membuka website
        driver.get("https://www.saucedemo.com/")

        # Mengisi username
        driver.find_element(By.ID, "user-name").send_keys("standard_user")

        # Mengisi password
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        # Klik tombol Login
        driver.find_element(By.ID, "login-button").click()

        # Menunggu halaman Products muncul
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "title")
            )
        )

        # Validasi hasil
        assert driver.find_element(By.CLASS_NAME, "title").text == "Products"

        print("TEST PASSED: Login berhasil")

    finally:
        driver.quit()

def test_login_wrong_password():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("wrong_password")
        driver.find_element(By.ID, "login-button").click()

        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        ).text

        assert "Username and password do not match" in error_message

        print("TEST PASSED: Sistem menolak password yang salah")

    finally:
        driver.quit()

def test_login_empty_username():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        ).text

        assert "Username is required" in error_message

        print("TEST PASSED: Sistem menolak login dengan username kosong")

    finally:
        driver.quit()

def test_login_empty_password():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("")
        driver.find_element(By.ID, "login-button").click()

        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        ).text

        assert "Password is required" in error_message

        print("TEST PASSED: Sistem menolak login dengan password kosong")

    finally:
        driver.quit()

# Menjalankan pengujian
test_login_valid()
test_login_wrong_password()
test_login_empty_username()
test_login_empty_password()