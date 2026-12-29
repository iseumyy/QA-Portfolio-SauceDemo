# TEST PLAN
## Website Login & Product Page Testing — SauceDemo

### 1. Project Overview
Proyek ini bertujuan menguji fitur login dan tampilan gambar produk pada website SauceDemo menggunakan metode Manual Testing dan Automation Testing.

Website: https://www.saucedemo.com/

### 2. Testing Objectives
- Memastikan pengguna dapat login menggunakan kredensial yang valid.
- Memastikan sistem menampilkan pesan kesalahan untuk kredensial yang tidak valid.
- Memastikan akun yang terkunci tidak dapat login.
- Memastikan gambar produk sesuai dengan nama dan deskripsi produk.

### 3. Scope of Testing

**In Scope:**
- Login menggunakan akun valid.
- Login dengan password salah.
- Login dengan username kosong.
- Login dengan password kosong.
- Login menggunakan akun terkunci.
- Pemeriksaan gambar produk pada halaman Products.

**Out of Scope:**
- Pengujian pembayaran sebenarnya.
- Pengujian keamanan mendalam.
- Pengujian performa dan beban server.

### 4. Testing Methodology
- Manual Testing
- Automation Testing

### 5. Tools & Technologies
- Selenium WebDriver
- Python
- Pytest
- Google Chrome
- Qase
- Jira
- Visual Studio Code

### 6. Test Environment
- Operating System: Windows 10/11
- Browser: Google Chrome
- Programming Language: Python
- Website: SauceDemo

### 7. Entry Criteria
- Website dapat diakses.
- Akun pengujian tersedia.
- Browser dan tools pengujian telah disiapkan.

### 8. Exit Criteria
- Seluruh test case yang direncanakan telah dieksekusi.
- Hasil pengujian telah didokumentasikan.
- Defect yang ditemukan telah dilaporkan.

### 9. Expected Deliverables
- Test Plan
- Test Cases
- Test Execution Results
- Automation Test Scripts
- Bug Reports
- Test Summary Report

### 10. Test Result Summary
Berdasarkan pengujian awal:
- 3 test Passed.
- 1 test Failed.
- 1 defect ditemukan pada tampilan gambar produk untuk akun problem_user.