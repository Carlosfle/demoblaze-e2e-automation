# Demoblaze Test Automation – Selenium + Pytest

This project contains automated UI tests for the Demoblaze demo e-commerce website using Selenium and Pytest.  
The goal of this project is to demonstrate a basic automation framework using the Page Object Model (POM) design pattern.

Application under test: https://www.demoblaze.com

---

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- WebDriver Manager

---

## Project Structure

project
│
├── pages
│ ├── home_page.py
│ ├── product_page.py
│ └── cart_page.py
│
├── tests
│ └── test_purchase_product.py
│
├── .gitignore
├── conftest.py
├── README.md
├── requirements.txt
└── TEST_CASES.md

### Pages

The `pages` directory contains Page Object Model classes that represent different pages of the application.

- **HomePage** – product selection
- **ProductPage** – add product to cart
- **CartPage** – cart operations and purchase flow

---

## Test Cases Implemented

The following automated tests are included:

- `test_add_product_to_cart`  
- `test_cart_page_loads`  
- `test_purchase_product`  
- `test_purchase_without_product`

Detailed manual descriptions of these test cases can be found in:

TEST_CASES.md

---

## Setup

Clone the repository from GitHub:
git clone https://github.com/Carlosfle/demoblaze-automation.git

Navigate to the project directory:
cd demoblaze-automation

Install the project dependencies:
pip install -r requirements.txt

---

## Running the Tests

To execute the automated test suite run:
pytest -v

Pytest will automatically discover and execute all tests located in the `tests` directory.

---

## Test Design

This project follows the **Page Object Model (POM)** design pattern.

The purpose of this pattern is to separate:
- Test logic
- Page interactions

This improves:
- Maintainability
- Readability
- Reusability of page actions

Each page of the application is represented by a class in the `pages` directory.

---

## Author

Carlos Flores
GitHub Profile:  
https://github.com/Carlosfle

QA Automation practice project created to demonstrate UI test automation using Selenium and Pytest.