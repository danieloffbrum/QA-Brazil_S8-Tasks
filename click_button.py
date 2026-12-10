import time

from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://cnt-54293f33-489b-4109-b0ad-ca872ee13c0b.containerhub.tripleten-services.com/")

# Faça o aplicativo aguardar 2 segundos para permitir que a página carregue
time.sleep(2)

driver.find_element(By.XPATH, "//button[@aria-pressed='false']").click()

time.sleep(2)

driver.quit()