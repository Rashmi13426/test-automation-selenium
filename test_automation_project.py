def is_valid_email(email):
    return "@" in email and "." in email

print(is_valid_email("test@gmail.com"))  # True
print(is_valid_email("testgmail.com"))   # False

def login(username, password):
    if username == "admin" and password == "123":
        return "Success"
    return "Fail"

def test_login():
    assert login("admin", "123") == "Success"
    assert login("admin", "wrong") == "Fail"
    assert login("", "") == "Fail"

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://example.com")

wait = WebDriverWait(driver, 10)

username = wait.until(EC.presence_of_element_located((By.ID, "username")))
username.send_keys("admin")

password = driver.find_element(By.ID, "password")
password.send_keys("123")

driver.find_element(By.ID, "login").click()

assert "Example" in driver.title

driver.quit()