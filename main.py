from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
import os

def realizar_desafio(clientes):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    url = "https://rpachallenge.com/"
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    start_button = driver.find_element(By.CSS_SELECTOR, 'button.uiColorButton')
    start_button.click()

    for client in clientes:
        firstName = client.get("First Name", "")
        lastName = client.get("Last Name", "")
        companyName = client.get("Company Name", "")
        roleInCompany = client.get("Role in Company", "")
        adress = client.get("Address", "")
        email = client.get("Email", "")
        phoneNumber = client.get("Phone Number", "")

        # Preencher campos (ajuste seletores se necessário)
        lastName_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelLastName"]')
        lastName_field.clear()
        lastName_field.send_keys(lastName)

        firstName_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelFirstName"]')
        firstName_field.clear()
        firstName_field.send_keys(firstName)

        email_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelEmail"]')
        email_field.clear()
        email_field.send_keys(email)

        phoneNumber_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelPhone"]')
        phoneNumber_field.clear()
        phoneNumber_field.send_keys(phoneNumber)

        adress_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelAddress"]')
        adress_field.clear()
        adress_field.send_keys(adress)

        roleInCompany_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelRole"]')
        roleInCompany_field.clear()
        roleInCompany_field.send_keys(roleInCompany)

        companyName_field = driver.find_element(By.CSS_SELECTOR, 'input[ng-reflect-name="labelCompanyName"]')
        companyName_field.clear()
        companyName_field.send_keys(companyName)

        # Submeter o formulário (procura um botão com texto "Submit")
        try:
            submit_btn = driver.find_element(By.CSS_SELECTOR, "input[type='submit'][value='Submit']")
            wait = WebDriverWait(driver, 10)
            submit_btn.click()
        except Exception:
            # se o seletor do botão for diferente, ajuste aqui
            pass

        wait = WebDriverWait(driver, 10)  


if __name__ == "__main__":
    json_path = os.path.join(os.path.dirname(__file__), "clientes.json")
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            clientes = json.load(f)

        clientes = [{k.strip(): v for k, v in cliente.items()} for cliente in clientes]
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {json_path}")
        raise
    except json.JSONDecodeError as e:
        print(f"Erro ao ler JSON: {e}")
        raise

    realizar_desafio(clientes)