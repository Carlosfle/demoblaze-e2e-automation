# Test Cases – Demoblaze Automation Project

This document describes the manual test cases that correspond to the automated tests implemented with Selenium and Pytest.

Application under test: https://www.demoblaze.com

---

## TC01 – test_add_product_to_cart

**Description**  
Verify that a user can add a product to the cart successfully.

**Steps**
1. Open the Demoblaze homepage.
2. Select the product "Samsung galaxy s6".
3. Click the **Add to cart** button.
4. Accept the confirmation alert.
5. Open the **Cart** page.

**Expected Result**  
The selected product appears in the cart table.

---

## TC02 – test_cart_page_loads

**Description**  
Verify that the cart page can be opened correctly from the homepage.

**Steps**
1. Open the Demoblaze homepage.
2. Click on **Cart** in the navigation bar.

**Expected Result**  
The browser navigates to the cart page and the cart view is displayed.

---

## TC03 – test_purchase_product

**Description**  
Verify that a user can successfully purchase a product.

**Steps**
1. Open the Demoblaze homepage.
2. Select a product.
3. Click **Add to cart**.
4. Accept the confirmation alert.
5. Open the **Cart** page.
6. Click **Place Order**.
7. Fill in the purchase form with valid data.
8. Click **Purchase**.

**Expected Result**  
A confirmation message appears: "Thank you for your purchase!"

---

## TC04 – test_purchase_without_product

**Description**  
Verify that the system prevents a purchase when the cart is empty.

**Steps**
1. Open the Demoblaze homepage.
2. Open the **Cart** page without adding any products.
3. Click **Place Order**.
4. Click **Purchase** without filling the form.

**Expected Result**  
An alert message appears: "Please fill out Name and Creditcard."