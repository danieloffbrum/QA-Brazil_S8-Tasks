import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# Abra uma nova instância do Chrome WebDriver
driver = webdriver.Chrome()

# Abra a URL especificada no navegador
driver.get("https://cnt-c8eb164f-f758-48e9-8996-934884481c5c.containerhub.tripleten-services.com/")

# Pause a execução por 2 segundos para permitir que a página carregue por completo
time.sleep(2)

# Encontre o campo de entrada DE e o campo de entrada PARA usando seus IDs
from_field = driver.find_element(By.ID, "from")
from_placeholder = from_field.get_attribute('placeholder')
to_field = driver.find_element(By.ID, "to")
to_placeholder = to_field.get_attribute('placeholder')

# Teste o atributo placeholder de cada campo de entrada para garantir que eles estejam exibindo o texto correto
assert from_placeholder == "East 2nd Street, 601"
assert to_placeholder == "1300 1st St"

# Feche o navegador e encerre a sessão do WebDriver
driver.quit()
