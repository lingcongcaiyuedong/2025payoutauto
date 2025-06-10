import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


chrome_service = Service(executable_path='E:\\pycharm\\project\\h5项目\\chromedriver.exe')


mobile_emulation = {
    "deviceMetrics": { "width": 400, "height": 800, "pixelRatio": 3.0 },
    "userAgent": "Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Mobile Safari/537.36"
}

options = webdriver.ChromeOptions()
options.add_experimental_option("mobileEmulation", mobile_emulation)
driver = webdriver.Chrome(service=chrome_service, options=options)





driver.get("https://payout-h5-test.xtgpay.com/103/Z3nsJgtTEE9")
time.sleep(3)
driver.execute_script("vConsole.hide()")




def jsclick(driver,method,elementValme):
    if method == 'css':
        target_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, elementValme))
        )

    # 使用JavaScript直接点击
        driver.execute_script("arguments[0].click();", target_element)


def jsclick2(driver,location):
    if location[0] == 'class':
        target_element = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, location[1]))
        )
        target_element = target_element[location[2]]
        return target_element
def tclick(element):
    # 使用JavaScript直接点击
    driver.execute_script("arguments[0].click();",element )

# location = (By.CLASS_NAME, "svg_box")
location2 = ('class',"svg_box",1)
tclick(jsclick2(driver,location2))
time.sleep(2)

jsclick(driver,'css',"van-button__text")
time.sleep(2)