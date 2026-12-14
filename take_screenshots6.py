# -*- coding: utf-8 -*-
"""Скриншоты для Лабораторной работы №6 (аутентификация и авторизация)."""
import os, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = r"C:\Users\10020\fitness_club"
SHOTS = os.path.join(BASE, "screenshots6")
os.makedirs(SHOTS, exist_ok=True)
HOST = "http://127.0.0.1:8000"

opts = webdriver.EdgeOptions()
opts.add_argument("--headless=new")
opts.add_argument("--disable-gpu")
opts.add_argument("--hide-scrollbars")
opts.add_argument("--window-size=1280,900")

driver = webdriver.Edge(options=opts)
wait = WebDriverWait(driver, 15)


def shot(name):
    driver.save_screenshot(os.path.join(SHOTS, name))
    print("saved", name)


def login(username, password):
    driver.get(HOST + "/memberships/login/")
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()
    # ждём редиректа на список
    wait.until(lambda d: "/memberships/" in d.current_url and "login" not in d.current_url)
    time.sleep(0.5)


def logout():
    driver.get(HOST + "/memberships/logout/")
    time.sleep(0.5)


# 1. Страница входа (аноним)
driver.get(HOST + "/memberships/login/")
wait.until(EC.presence_of_element_located((By.NAME, "username")))
shot("01_login.png")

# 2. manager — список (с поиском и кнопками)
login("manager", "manager12345")
shot("02_manager_list.png")

# 3. manager — поиск по ФИО
driver.get(HOST + "/memberships/?query=%D0%98%D0%B2%D0%B0%D0%BD%D0%BE%D0%B2")
time.sleep(0.5)
shot("03_manager_search.png")

# 4. manager — детали (с кнопками Изменить/Удалить)
driver.get(HOST + "/memberships/1/")
time.sleep(0.5)
shot("04_manager_detail.png")

# 5. viewer — список (без поиска и кнопок)
logout()
login("viewer", "viewer12345")
shot("05_viewer_list.png")

# 6. viewer — детали (без кнопок)
driver.get(HOST + "/memberships/1/")
time.sleep(0.5)
shot("06_viewer_detail.png")

# 7. viewer — попытка открыть создание (403)
driver.get(HOST + "/memberships/create/")
time.sleep(0.5)
shot("07_viewer_forbidden.png")

driver.quit()
print("Готово. Скриншоты в", SHOTS)
