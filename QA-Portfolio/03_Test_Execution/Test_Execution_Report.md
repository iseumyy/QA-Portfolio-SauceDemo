# TEST EXECUTION REPORT
## Website Login & Product Page Testing — SauceDemo

### 1. Execution Overview

| Information | Details |
|---|---|
| Project | SauceDemo Website Testing |
| Test Environment | Windows 10/11 |
| Browser | Google Chrome |
| Automation Tool | Selenium WebDriver |
| Programming Language | Python |
| Test Framework | Pytest |
| Tester | Nursyamsiah Fajriah |

### 2. Test Execution Results

Pengujian gabungan terakhir menjalankan empat test:

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-01 | Login valid | Berhasil masuk ke Products | Berhasil masuk | Passed |
| TC-02 | Password salah | Pesan kesalahan ditampilkan | Pesan kesalahan ditampilkan | Passed |
| TC-05 | Akun terkunci | Login ditolak | Login ditolak | Passed |
| TC-06 | Gambar produk | Gambar sesuai produk | Semua gambar menampilkan gambar anjing yang sama | Failed |

Catatan: TC-03 dan TC-04 telah berhasil diuji pada eksekusi login sebelumnya, tetapi tidak termasuk dalam pengujian gabungan terakhir.

### 3. Execution Summary

| Result | Total |
|---|---:|
| Passed | 3 |
| Failed | 1 |
| Skipped | 0 |
| Total Tests | 4 |

Pass Rate: 75%

### 4. Defect Found

**Defect ID:** D-1  
**Jira Issue:** KAN-7  
**Title:** All products display incorrect images on the Products page.

**Description:**

Seluruh produk pada halaman Products menampilkan gambar anjing yang sama ketika menggunakan akun problem_user.

**Expected Result:**

Setiap produk menampilkan gambar yang sesuai dengan nama dan deskripsinya.

**Actual Result:**

Semua produk menampilkan gambar yang sama dan tidak sesuai dengan informasi produk.

**Severity:** Major  
**Status:** Open

### 5. Evidence

Evidence yang dikumpulkan:
- Screenshot halaman Products.
- Screenshot hasil automation testing.
- Screenshot error pada terminal.
- HTML test report.

### 6. Conclusion

Berdasarkan pengujian gabungan, tiga test berhasil dan satu test gagal.

Automation testing berhasil mengidentifikasi ketidaksesuaian gambar produk pada akun problem_user.

Defect telah didokumentasikan di Qase dengan ID D-1 dan dilaporkan melalui Jira dengan issue KAN-7.