# FINAL QA TEST REPORT
## SauceDemo Website Testing

### 1. Project Overview

Proyek ini bertujuan untuk melakukan pengujian perangkat lunak (Software Testing) pada website SauceDemo.

Pengujian dilakukan untuk memastikan fungsi login berjalan sesuai harapan serta memeriksa kesesuaian gambar produk pada halaman Products.

### 2. Testing Environment

| Item | Description |
|---|---|
| Website | https://www.saucedemo.com/ |
| Browser | Google Chrome |
| Operating System | Windows |
| Programming Language | Python |
| Automation Tool | Selenium WebDriver |
| Testing Framework | Pytest |
| Test Management | Qase |
| Bug Tracking | Jira |

### 3. Testing Scope

Pengujian mencakup beberapa skenario berikut:

**Login Testing**
- Valid login menggunakan akun standard_user.
- Login menggunakan password yang salah.
- Login dengan username kosong.
- Login dengan password kosong.
- Login menggunakan akun locked_out_user.
- Data-driven login testing.

**Product Page Testing**
- Memeriksa jumlah gambar produk.
- Memeriksa kesamaan sumber gambar produk.
- Memastikan gambar produk ditampilkan dengan benar.

### 4. Test Execution Summary

Berdasarkan eksekusi gabungan terakhir:

| Test Result | Total |
|---|---:|
| Passed | 3 |
| Failed | 1 |
| Skipped | 0 |
| Total Test Cases | 4 |

Catatan: Hasil ini merupakan ringkasan eksekusi terakhir, bukan akumulasi seluruh pengujian sebelumnya.

### 5. Defect Summary

Ditemukan satu defect pada halaman Products ketika menggunakan akun problem_user.

| Attribute | Description |
|---|---|
| Bug ID | KAN-7 |
| Title | All products display incorrect images on Products page |
| Module | Products |
| Test Account | problem_user |
| Severity | Major |
| Priority | Medium |
| Status | Open |

**Actual Result:**

Semua produk menampilkan gambar anjing yang sama sehingga tidak sesuai dengan nama dan deskripsi produk.

**Expected Result:**

Setiap produk menampilkan gambar yang sesuai dengan nama dan deskripsi masing-masing.

**Evidence:**

bug_product_images.png

### 6. Automation Testing

Automation testing dilakukan menggunakan Selenium WebDriver dengan Python dan Pytest.

Implementasi pengujian mencakup:
- Automated login testing.
- Data-driven testing menggunakan pytest.mark.parametrize.
- Product image validation.
- WebDriverWait untuk menunggu elemen halaman.
- Screenshot evidence ketika terjadi kegagalan.
- HTML test report generation.

### 7. Tools Used

- Visual Studio Code
- Python
- Selenium WebDriver
- Pytest
- Qase
- Jira
- Google Chrome

### 8. Conclusion

Berdasarkan pengujian yang telah dilakukan, skenario login berhasil divalidasi melalui automated testing.

Selain itu, ditemukan satu defect pada halaman Products ketika menggunakan akun problem_user, yaitu seluruh produk menampilkan gambar yang sama.

Defect tersebut telah didokumentasikan melalui Qase dan Jira dengan ID KAN-7 dan berstatus Open.

### 9. Recommendation

- Melakukan perbaikan pada tampilan gambar produk untuk akun problem_user.
- Melakukan retesting setelah defect diperbaiki.
- Melakukan regression testing untuk memastikan fungsi lainnya tetap berjalan dengan baik.
- Menambahkan skenario pengujian untuk fitur produk dan keranjang belanja.