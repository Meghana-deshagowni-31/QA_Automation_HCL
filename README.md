# QA Automation Project (Selenium + Pytest)

This project is a simple QA Automation framework built using **Python**, **Selenium WebDriver**, and **Pytest**.
It supports automated testing with screenshot capture on failure and HTML report generation.

---

## ✅ Tech Stack
- Python 3.x
- Selenium
- Pytest
- Pytest-HTML

---

## 📂 Project Structure
QA_Automation_HCL/
│── pages/
│ ├── login_page.py
│ ├── forgot_password_page.py
│
│── tests/
│ ├── test_login.py
│ ├── test_forgot_password.py
│
│── utils/
│ ├── logger.py
│
│── reports/
│ ├── report.html
│ ├── screenshots/
│
│── conftest.py
│── pytest.ini
│── requirements.txt
│── README.md

---

## ✅ Setup & Installation

Install required packages:

```bash
pip install -r requirements.txt
pytest -v
pytest
