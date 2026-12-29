from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_product_images_problem_user():
    driver = webdriver.Chrome()

    try:
        # Membuka SauceDemo
        driver.get("https://www.saucedemo.com/")

        # Login menggunakan problem_user
        driver.find_element(By.ID, "user-name").send_keys("problem_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Menunggu halaman Products
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_item")
            )
        )

        # Mengambil seluruh gambar produk
        images = driver.find_elements(
            By.CSS_SELECTOR, ".inventory_item_img img"
        )

        # Memeriksa gambar produk
        image_sources = [image.get_attribute("src") for image in images]

        print("Jumlah gambar produk:", len(image_sources))
        print("Sumber gambar:", image_sources)

        # Memastikan gambar tidak semuanya sama
        assert len(set(image_sources)) > 1, (
            "BUG: Semua produk menampilkan gambar yang sama!"
        )

    except AssertionError:
        driver.save_screenshot("bug_product_images.png")
        print("Evidence berhasil disimpan!")
        raise

    finally:
        driver.quit()