from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

# Abra a página inicial do Urban Routes
driver.get('https://cnt-e8c6f659-b88a-45c8-af04-e146e03f381e.containerhub.tripleten-services.com?lng=pt')

# Verifique se a URL contém tripleten-services.com
assert 'tripleten-services.com' in driver.current_url

# Feche o navegador
driver.quit()
