import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# Abra uma nova instância do Chrome WebDriver
driver = webdriver.Chrome()

# Abra a URL especificada no navegador
driver.get("https://cnt-c8eb164f-f758-48e9-8996-934884481c5c.containerhub.tripleten-services.com/")

# Pause a execução por 2 segundos para permitir que a página carregue por completo
time.sleep(2)

# Encontre todos os elementos na página usando um seletor de XPath
elements = driver.find_elements(By.XPATH,  "//*[@class= 'dst-picker-marker']")

# Verifique se o número de elementos encontrados é maior que 1 usando len()
assert len(elements) > 1

# Feche o navegador e encerre a sessão do WebDriver
driver.quit()

