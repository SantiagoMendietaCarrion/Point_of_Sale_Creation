# Importación de librerías
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Modo detach
options = Options()
options.add_experimental_option("detach", True)

# Abrir el navegador
driver = webdriver.Chrome(options=options)
driver.get("https://pruebas.farmaciascuxibamba.com.ec/")
driver.maximize_window()

# Espera
wait = WebDriverWait(driver, 10)

# Funciones
def button_available(type, text):
    element = wait.until(
        EC.element_to_be_clickable((type, text))
    )
    return element


def input_available(type, text):
    element = wait.until(
        EC.presence_of_element_located((type, text))
    )
    return element

# Click en el enlace Iniciar Sesión
form_login = button_available(By.XPATH, "//header//a[text()='Iniciar sesión']")
form_login.click()

# Llenar los campos para Iniciar Sesion
email_input = input_available(By.ID, "login")
email_input.send_keys("info@solnustec.com")
password_input = input_available(By.ID, "password")
password_input.send_keys("@solnusSoft_2024")

# Click en el botón Iniciar Sesión
button_login = button_available(By.XPATH, "//form//button[text()='Iniciar sesión']")
button_login.click()

# Click en el enlace Punto de venta
link_aside_point_of_sale = button_available(By.XPATH, "//li[@class='nav-item']/a[@class='nav-link']/span[text()='Punto de venta']")
link_aside_point_of_sale.click()

# Click en Configuración
link_configuration = button_available(By.XPATH, "//nav[@class='o_main_navbar']//span[text()='Configuración']")
link_configuration.click()

# Click en punto de venta del menú desplegable
link_dropdown_point_of_sale = button_available(By.XPATH, "//div[@class='o-dropdown--menu dropdown-menu d-block']/a[text()='Punto de venta']")
link_dropdown_point_of_sale.click()

# Click en Nuevo punto de venta
#button_new_point_of_sale = button_available(By.XPATH, "div[]/button[@class='btn btn-primary o_list_button_add' and normalize-space()='Nuevo']")
#button_new_point_of_sale.click()

# Cerrar el navegador
#input("Presione una tecla para cerrar: ")
#driver.quit()