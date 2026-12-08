from selenium import webdriver
from page import UrbanRoutesPage

# Crie uma classe para ambos os testes
class TestUrbanRoutes:

    def test_drive_personal_camping_option(self):
        driver = webdriver.Chrome()
        driver.get('https://cnt-fda03c6e-331e-4c39-b308-d71786deac0d.containerhub.tripleten-services.com')
        # Crie uma instância da classe de página
        urban_routes_page = UrbanRoutesPage(driver)

        # Adicione esperas implícitas para que os elementos da web tenham tempo de carregar
        driver.implicitly_wait(3)

        # Escolha a etapa do carro de camping para inserir "De", "Para" e clicar em "personal_option",
        # "carsharing_icon", "book_button", e "camping"
        urban_routes_page.choose_camping_car('East 2nd Street, 601', '1300 1st St')

        # Verifique se o texto exibe "Audi A3 Sedã"
        actual_value = urban_routes_page.get_audi_text()
        expected_value = "Audi A3 Sedã"
        assert expected_value in actual_value, f"Esperado '{expected_value}', mas recebeu '{actual_value}'"
        driver.quit()

    def test_add_driver_license_personal_camping_option(self):
        driver = webdriver.Chrome()
        driver.get('https://cnt-fda03c6e-331e-4c39-b308-d71786deac0d.containerhub.tripleten-services.com')

        # Crie uma instância da classe de página
        urban_routes_page = UrbanRoutesPage(driver)
        # Adicione esperas implícitas para que os elementos da web tenham tempo de carregar
        driver.implicitly_wait(3)

        # Escolha a etapa do carro de camping para inserir "De", "Para" e clicar em "personal_option",
        # "carsharing_icon", "book_button", e "camping"
        urban_routes_page.choose_camping_car('East 2nd Street, 601', '1300 1st St')

        # Adicionar a etapa de carteira de motorista para clicar em "adding_driver_license";
        # para inserir "first_name", "last_name", "date_of_birth", "number"; e
        # para clicar em "title" e "add_button"
        urban_routes_page.adding_driver_license('Anna', 'Smith', '24.04.1889', '01 01 123456')

        # Verifique se a carteira de motorista foi adicionada
        actual_value = urban_routes_page.get_verification_text()
        expected_value = "Obrigado!"
        assert expected_value in actual_value, f"Esperado '{expected_value}', mas recebeu '{actual_value}'"
        driver.quit()
