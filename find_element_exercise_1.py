from selenium.webdriver.common.by import By
from selenium import webdriver
import time

# Abra uma nova instância do Chrome WebDriver
driver = webdriver.Chrome()

# Abra a URL especificada no navegador
driver.get("https://cnt-b73184a2-280c-4e62-ba19-8f79104ad859.containerhub.tripleten-services.com/")

# Pause a execução por 2 segundos para permitir que a página carregue por completo
time.sleep(2)

# Encontre o elemento de título usando seu seletor de CSS
driver.find_element(By.CSS_SELECTOR, '.logo-disclaimer')

# Feche o navegador e encerre a sessão do WebDriver
driver.quit()
