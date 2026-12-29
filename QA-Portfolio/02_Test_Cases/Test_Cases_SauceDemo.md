# TEST SCENARIOS & TEST CASES
## Website Login & Product Page Testing — SauceDemo

### 1. Test Scenario

| Scenario ID | Test Scenario |
|---|---|
| TS-01 | Menguji login dengan kredensial valid |
| TS-02 | Menguji login dengan password salah |
| TS-03 | Menguji login dengan username kosong |
| TS-04 | Menguji login dengan password kosong |
| TS-05 | Menguji login menggunakan akun terkunci |
| TS-06 | Menguji kesesuaian gambar produk pada halaman Products |

### 2. Test Cases

#### TC-01 — Login dengan kredensial valid
- Objective: Memastikan pengguna berhasil masuk.
- Test Data:
  - Username: standard_user
  - Password: secret_sauce
- Steps:
  1. Buka halaman SauceDemo.
  2. Masukkan username valid.
  3. Masukkan password valid.
  4. Klik tombol Login.
- Expected Result: Pengguna berhasil masuk ke halaman Products.
- Automation Result: Passed.

#### TC-02 — Login dengan password salah
- Objective: Memastikan sistem menolak password yang salah.
- Test Data:
  - Username: standard_user
  - Password: wrong_password
- Steps:
  1. Buka halaman login.
  2. Masukkan username valid.
  3. Masukkan password yang salah.
  4. Klik Login.
- Expected Result: Sistem menampilkan pesan kesalahan.
- Automation Result: Passed.

#### TC-03 — Login dengan username kosong
- Objective: Memastikan sistem memvalidasi username.
- Test Data:
  - Username: kosong
  - Password: secret_sauce
- Steps:
  1. Buka halaman login.
  2. Kosongkan username.
  3. Masukkan password.
  4. Klik Login.
- Expected Result: Sistem menampilkan pesan "Username is required".
- Automation Result: Passed.

#### TC-04 — Login dengan password kosong
- Objective: Memastikan sistem memvalidasi password.
- Test Data:
  - Username: standard_user
  - Password: kosong
- Steps:
  1. Buka halaman login.
  2. Masukkan username.
  3. Kosongkan password.
  4. Klik Login.
- Expected Result: Sistem menampilkan pesan "Password is required".
- Automation Result: Passed.

#### TC-05 — Login menggunakan akun terkunci
- Objective: Memastikan akun yang terkunci tidak dapat masuk.
- Test Data:
  - Username: locked_out_user
  - Password: secret_sauce
- Steps:
  1. Buka halaman login.
  2. Masukkan username locked_out_user.
  3. Masukkan password.
  4. Klik Login.
- Expected Result: Sistem menampilkan pesan bahwa pengguna terkunci.
- Automation Result: Passed.

#### TC-06 — Memeriksa gambar produk
- Objective: Memastikan gambar produk sesuai dengan nama dan deskripsi produk.
- Test Data:
  - Username: problem_user
  - Password: secret_sauce
- Steps:
  1. Login menggunakan akun problem_user.
  2. Masuk ke halaman Products.
  3. Periksa gambar setiap produk.
  4. Bandingkan gambar dengan nama dan deskripsi produk.
- Expected Result: Setiap produk menampilkan gambar yang sesuai.
- Actual Result: Semua produk menampilkan gambar anjing yang sama.
- Automation Result: Failed.
- Defect Reference: D-1 / Jira KAN-7.

### 3. Test Execution Summary

| Test Case | Result |
|---|---|
| TC-01 | Passed |
| TC-02 | Passed |
| TC-03 | Passed |
| TC-04 | Passed |
| TC-05 | Passed |
| TC-06 | Failed |

Total: 6 test scenarios/cases documented.