# BUG REPORT
## All Products Display the Same Image on Products Page

### 1. Bug Information

| Field | Details |
|---|---|
| Bug ID | KAN-7 |
| Project | SauceDemo |
| Module | Products Page |
| Reported By | Nursyamsiah Fajriah |
| Severity | Major |
| Priority | Medium |
| Status | Open |
| Testing Method | Automation Testing |

### 2. Bug Description

When logging in using the `problem_user` account, all products on the Products page display the same dog image instead of their respective product images.

### 3. Environment

- Website: SauceDemo
- Browser: Google Chrome
- Operating System: Windows
- Automation Tool: Selenium WebDriver
- Programming Language: Python
- Test Account: problem_user

### 4. Steps to Reproduce

1. Open https://www.saucedemo.com/
2. Enter username: `problem_user`.
3. Enter password: `secret_sauce`.
4. Click the Login button.
5. Navigate to the Products page.
6. Observe the product images.

### 5. Expected Result

Each product should display an image corresponding to its product name and description.

### 6. Actual Result

All products display the same dog image, which does not match their product names and descriptions.

### 7. Evidence

Screenshot: `bug_product_images.png`

### 8. Test Reference

- Qase Defect: D-1
- Qase Test Case: WLT-4
- Jira Issue: KAN-7
- Automation Test: `test_product_images_problem_user`

### 9. Conclusion

The defect was identified through Selenium automation testing and documented in Qase and Jira.

The issue remains Open pending further investigation and resolution.