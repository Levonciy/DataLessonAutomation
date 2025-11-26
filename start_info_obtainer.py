from selenium import webdriver
from selenium.webdriver.common.by import By

from project_types import StartInfo


def obtain_token() -> StartInfo:
    """Получение основных данных, необходимых для всей дальнейшей работы

    Returns:
        StartInfo: токены и куки всякие
    """
    driver = webdriver.Chrome()
    driver.get("https://xn--h1adlhdnlo2c.xn--p1ai/lessons/ai-evolution")
    token_input = driver.find_element(By.XPATH, "//input[@name='_token']")
    token = token_input.get_attribute("value")
    
    cookies = driver.get_cookies()
    cookies_dict = {}
    
    for cookie in cookies:
        cookies_dict[cookie["name"]] = cookie["value"]
    
    driver.close()
    
    assert token
    
    return StartInfo(token=token, cookies=cookies_dict)