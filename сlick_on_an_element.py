import time

from selenium.webdriver.common.by import By
from selenium import webdriver

# Abra uma nova instância do Chrome WebDriver
driver = webdriver.Chrome()

# Abra a URL especificada no navegador
driver.get("https://cnt-54293f33-489b-4109-b0ad-ca872ee13c0b.containerhub.tripleten-services.com/")

# Pause a execução por 2 segundos para permitir que a página carregue por completo
time.sleep(2)

# Encontre o botão usando seu XPath e clique nele
driver.find_element(By.XPATH, "//button[@class= 'close-button input-close-button']").click()

# Pause a execução por 2 segundos para permitir que você veja os resultados do clique
time.sleep(2)

# Feche o navegador e encerre a sessão do WebDriver
driver.quit()
