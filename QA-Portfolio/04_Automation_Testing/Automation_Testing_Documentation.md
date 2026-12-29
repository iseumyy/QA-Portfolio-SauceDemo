# AUTOMATION TESTING DOCUMENTATION
## Website Login & Product Page Testing — SauceDemo

### 1. Overview

Automation testing dilakukan untuk menguji fitur login dan tampilan gambar produk pada website SauceDemo.

Pengujian menggunakan Selenium WebDriver dengan bahasa pemrograman Python dan framework Pytest.

### 2. Tools & Technologies

| Tools | Function |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Mengotomatisasi interaksi browser |
| Pytest | Menjalankan dan mengelola test |
| Google Chrome | Browser untuk pengujian |
| Visual Studio Code | Code editor |

### 3. Automation Test Scenarios

Pengujian otomatis mencakup:

1. Login menggunakan kredensial valid.
2. Login menggunakan password salah.
3. Login dengan username kosong.
4. Login dengan password kosong.
5. Login menggunakan akun terkunci.
6. Memeriksa kesesuaian gambar produk menggunakan akun problem_user.

### 4. Automation Implementation

Beberapa fungsi Selenium yang digunakan:

- `webdriver.Chrome()` untuk membuka browser Chrome.
- `driver.get()` untuk mengakses website.
- `find_element()` untuk menemukan elemen pada halaman.
- `send_keys()` untuk memasukkan data.
- `click()` untuk menekan tombol.
- `WebDriverWait()` untuk menunggu elemen tampil.
- `assert` untuk memvalidasi hasil pengujian.
- `save_screenshot()` untuk menyimpan bukti pengujian.
- `driver.quit()` untuk menutup browser.

### 5. Data-Driven Testing

Pengujian login menggunakan `pytest.mark.parametrize` untuk menjalankan beberapa kombinasi username dan password.

Pendekatan ini membantu menguji berbagai kondisi login tanpa menulis fungsi pengujian terpisah untuk setiap kombinasi data.

### 6. Evidence Collection

Automation script juga digunakan untuk mengumpulkan screenshot sebagai bukti pengujian.

Contoh evidence:
- Screenshot login berhasil.
- Screenshot pesan kesalahan login.
- Screenshot akun terkunci.
- Screenshot ketidaksesuaian gambar produk.

### 7. Test Execution

Perintah untuk menjalankan pengujian:

`python -m pytest -v test_sauce_login.py test_sauce_products.py`

Untuk menghasilkan laporan HTML:

`python -m pytest -v test_sauce_login.py test_sauce_products.py --html=final_report.html --self-contained-html`

### 8. Result

Automation testing berhasil menjalankan pengujian login dan mendeteksi ketidaksesuaian gambar produk pada akun problem_user.

Satu defect telah didokumentasikan melalui Qase dan Jira.

### 9. Conclusion

Penggunaan Selenium dan Pytest membantu mengotomatisasi proses pengujian, memvalidasi hasil aktual terhadap hasil yang diharapkan, serta mengumpulkan evidence ketika ditemukan kegagalan.