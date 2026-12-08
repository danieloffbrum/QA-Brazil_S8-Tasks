import time
from selenium import webdriver
from page import UrbanRoutesPage  # Importar a classe POM

def test_personal_carsharing_option():
    # Etapa 1: Abra o aplicativo e atualize a URL após iniciar o servidor
    driver = webdriver.Chrome()
    driver.get('https://cnt-d95e69b0-5cec-467c-8f82-ae83be6c05bc.containerhub.tripleten-services.com?lng=pt')
    time.sleep(5)

# Crie uma instância da classe de página
    urban_routes_page = UrbanRoutesPage(driver)

    # Etapa 3: use métodos POM para executar ações na página
    # Insira os locais "De" e "Para".
    urban_routes_page.enter_from_location('East 2nd Street, 601')
    urban_routes_page.enter_to_location('1300 1st St')

 # Selecione a opção "Personal".
    urban_routes_page.click_personal_option()
    time.sleep(2)  # Adicione atraso para visibilidade; opcional

 # Clique no ícone "Carsharing".
    urban_routes_page.click_carsharing_icon()
    time.sleep(2)  # Adicione atraso para visibilidade; opcional

# Clique no botao "Reservar".
    urban_routes_page.click_reserve_button()
    time.sleep(2)  # Adicione atraso para visibilidade; opcional

# Clique no ícone "Camping".
    urban_routes_page.click_camping_icon()
    time.sleep(2)  # Adicione atraso para visibilidade; opcional

 # Etapa 4: Verifique se o texto "Audi A3 Sedã" é exibido corretamente
    actual_value = urban_routes_page.get_audi_text()
    expected_value = "Audi A3 Sedã"
    assert expected_value in actual_value, f"Esperado '{expected_value}', mas obtido '{actual_value}'"
    time.sleep(2)

    # Feche o driver
    driver.quit()