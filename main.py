from selenium import webdriver
import time
from page import UrbanRoutesPage
from helpers import retrieve_phone_code

# Crie uma classe para ambos os testes
class TestUrbanRoutes:

    # Inicialize o driver do Chrome uma vez para a classe
    @classmethod
    def setup_class(cls):
        # o código que você adicionou no sprint anterior

        # não modifique, pois precisamos do registro adicional habilitado para recuperar o código de confirmação do telefone
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()

    def test_personal_taxi(self):
        # Etapa 1: Abra o aplicativo e atualize a URL após iniciar o servidor
        self.driver.get('https://cnt-d5e4fb9d-70b4-4745-b342-f143b3ff6e61.containerhub.tripleten-services.com?lng=pt')
        time.sleep(2)

        # Crie uma instância da classe de página
        urban_routes_main_page = UrbanRoutesPage(self.driver)

        # Inserir De
        urban_routes_main_page.enter_from_location('East 2nd Street, 601')

        # Inserir Para
        urban_routes_main_page.enter_to_location('1300 1st St')

        # Clicar Personal
        urban_routes_main_page.click_personal_option()
        time.sleep(2)

        #Clicar no icone do taxi
        urban_routes_main_page.click_taxi_option()
        time.sleep(2)

        #Clicar no botao de chamar um taxi
        urban_routes_main_page.click_call_taxi_button()

        #Clicar na opcao comfort
        urban_routes_main_page.click_comfort_option()
        time.sleep(1)

        #Clicar no numero de telefone
        urban_routes_main_page.click_phone_number()

        #Inserir o numero de telefone
        urban_routes_main_page.enter_popup_phone_number('+13068071672')
        time.sleep(1)

        #Clicar no botao Proximo
        urban_routes_main_page.click_next_button()

        code = retrieve_phone_code(self.driver)

        # Inserir o codigo
        urban_routes_main_page.enter_phone_code(code)

        #Clicar no botao de Confirmar
        urban_routes_main_page.click_confirm_button()

        #Clicar em metodo de pagamento
        urban_routes_main_page.click_pay_method()
        time.sleep(1)

        #Clicar em adicionar cartao
        urban_routes_main_page.click_add_card()

        #Inserir numero do cartao
        urban_routes_main_page.enter_card_number('01 01 123456')

        #Inserir codigo CVV do cartao
        urban_routes_main_page.enter_card_code('12')

        #CLicar no titulo
        urban_routes_main_page.click_elsewhere()

        #Clicar no botao adcionar
        urban_routes_main_page.click_add_card_button()

        #Inserir um comentario para o motorista
        urban_routes_main_page.enter_comment('Pode buzinar duas vezes quando chegar no endereco')

        #Adicionar Cobertor e lencois
        urban_routes_main_page.click_blankets_button()

        #Ativar o botao
        assert urban_routes_main_page.is_blankets_switch() == True

        #Adcionar dois sorvetes
        urban_routes_main_page.click_icecream_locator(2)

        #Clicar em Chamar taxi
        urban_routes_main_page.click_confirm_order_button()


    # Feche o navegador depois que todos os testes forem feitos
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()