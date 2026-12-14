# -*- coding: utf-8 -*-
"""Генерация отчёта по Лабораторной работе №5 (Шаблоны Django).

Формат повторяет Лабораторную работу №4: Markdown-текст (заголовки #, **жирный**,
блоки кода ```), но вместо текстовых заглушек скриншотов вставлены настоящие изображения.
"""
import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = r"C:\Users\10020\fitness_club"
APP = os.path.join(BASE, "memberships")
TPL = os.path.join(APP, "templates")
SHOTS = os.path.join(BASE, "screenshots")
OUT = r"C:\Users\10020\Downloads\Лабораторная работа №5-Чжао Линьчао.docx"

doc = Document()


def md(text=""):
    p = doc.add_paragraph()
    if text:
        p.add_run(text)
    return p


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().rstrip("\n")


def code_block(lang, code):
    md("```" + lang)
    for line in code.split("\n"):
        md(line)
    md("```")


def screenshot(number, caption, filename):
    md("**Рисунок %d — %s**" % (number, caption))
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(os.path.join(SHOTS, filename), width=Inches(6.0))
    md("")


# ================= ШАПКА =================
md("# Лабораторная работа №5")
md("")
md("**Тема:** Работа с шаблонами в Django")
md("")
md("**Выполнил(а):** Чжао ЛиньЧао")
md("")
md("**Группа:** ПРИК-223")
md("")
md("---")
md("")

# ================= 1. ЦЕЛЬ =================
md("## 1. Цель работы")
md("")
md("- Изучить работу с шаблонами в веб-фреймворке Django.")
md("- Освоить наследование шаблонов (тег `extends`) и включение фрагментов (тег `include`).")
md("- Научиться работать с формами на основе моделей (`ModelForm`) и обычными формами.")
md("- Реализовать CRUD-операции (создание, просмотр, редактирование, удаление) через представления.")
md("- Реализовать поиск по полю модели.")
md("")
md("---")
md("")

# ================= 2. ПРЕДМЕТНАЯ ОБЛАСТЬ =================
md("## 2. Описание предметной области и сущности")
md("")
md("### 2.1 Предметная область")
md("")
md("Предметной областью данной работы является **система учёта абонементов фитнес-клуба**. "
   "Система предназначена для ведения списка клиентов, типов их абонементов и дат окончания.")
md("")
md("**Отличие от лабораторной работы №4:** в работе №4 данные предоставлялись через REST API "
   "(Django REST Framework), а в данной работе взаимодействие с данными выполняется через "
   "HTML-страницы и формы, которые строятся с помощью шаблонов Django.")
md("")
md("### 2.2 Описание сущности")
md("")
md("Основная сущность — **Абонемент (Membership)**.")
md("")
md("### 2.3 Описание полей сущности")
md("")
md("| Поле | Тип | Описание |")
md("|---|---|---|")
md("| id | int | Уникальный идентификатор, генерируется автоматически |")
md("| client_name | str | ФИО клиента |")
md("| membership_type | str | Тип абонемента |")
md("| valid_until | date | Дата окончания абонемента |")
md("")
md("---")
md("")

# ================= 3. МОДЕЛЬ =================
md("## 3. Описание модели")
md("")
md("### 3.1 Модель (memberships/models.py)")
md("")
code_block("python", read(os.path.join(APP, "models.py")))
md("")
md("**Пояснение:**")
md("")
md("- Поле `id` не описано явно — Django автоматически добавляет автоинкрементный первичный ключ.")
md("- Параметр `verbose_name` задаёт подписи полей в формах.")
md("")
md("### 3.2 Миграции")
md("")
code_block("bash", "python manage.py makemigrations\npython manage.py migrate")
md("")
md("В результате выполнения команд создана таблица `memberships_membership` в базе данных SQLite.")
md("")
md("---")
md("")

# ================= 4. КОД (формы/представления/маршруты) =================
md("## 4. Код описания форм, представлений и маршрутов")
md("")
md("### 4.1 Формы (memberships/forms.py)")
md("")
code_block("python", read(os.path.join(APP, "forms.py")))
md("")
md("### 4.2 Представления (memberships/views.py)")
md("")
code_block("python", read(os.path.join(APP, "views.py")))
md("")
md("### 4.3 Маршруты приложения (memberships/urls.py)")
md("")
code_block("python", read(os.path.join(APP, "urls.py")))
md("")
md("### 4.4 Корневые маршруты проекта (fitness_project/urls.py)")
md("")
code_block("python", read(os.path.join(BASE, "fitness_project", "urls.py")))
md("")
md("### 4.5 Регистрация приложения (fitness_project/settings.py, фрагмент)")
md("")
code_block("python",
           "INSTALLED_APPS = [\n"
           "    'django.contrib.admin',\n"
           "    'django.contrib.auth',\n"
           "    'django.contrib.contenttypes',\n"
           "    'django.contrib.sessions',\n"
           "    'django.contrib.messages',\n"
           "    'django.contrib.staticfiles',\n"
           "    'memberships',\n"
           "]")
md("")
md("### 4.6 Регистрация модели в админ-панели (memberships/admin.py)")
md("")
code_block("python", read(os.path.join(APP, "admin.py")))
md("")
md("---")
md("")

# ================= 5. ШАБЛОНЫ =================
md("## 5. Шаблоны")
md("")
md("Для оформления страниц используется наследование шаблонов. Базовый шаблон `base.html` "
   "задаёт общую структуру и включает меню `menu.html` с помощью тега `include`.")
md("")
md("### 5.1 Базовый шаблон (templates/base.html)")
md("")
code_block("html", read(os.path.join(TPL, "base.html")))
md("")
md("### 5.2 Меню (templates/menu.html)")
md("")
code_block("html", read(os.path.join(TPL, "menu.html")))
md("")
md("### 5.3 Список абонементов (templates/memberships/membership_list.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_list.html")))
md("")
md("### 5.4 Детали абонемента (templates/memberships/membership_detail.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_detail.html")))
md("")
md("### 5.5 Форма создания/редактирования (templates/memberships/membership_form.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_form.html")))
md("")
md("### 5.6 Подтверждение удаления (templates/memberships/membership_confirm_delete.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_confirm_delete.html")))
md("")
md("---")
md("")

# ================= 6. СКРИНШОТЫ =================
md("## 6. Скриншоты работы приложения")
md("")
md("Приложение запускается командой `python manage.py runserver` и доступно по адресу "
   "`http://127.0.0.1:8000/memberships/`.")
md("")

screenshot(1, "Список абонементов (главная страница)", "01_list.png")
screenshot(2, "Страница создания абонемента", "02_create.png")
screenshot(3, "Страница просмотра абонемента", "03_detail.png")
screenshot(4, "Поиск по ФИО", "04_search.png")
screenshot(5, "Страница редактирования абонемента", "05_edit.png")
screenshot(6, "Страница подтверждения удаления", "06_delete.png")

md("---")
md("")

# ================= 7. ВЫВОДЫ =================
md("## 7. Выводы")
md("")
md("В ходе выполнения лабораторной работы была изучена работа с шаблонами в веб-фреймворке "
   "Django и разработано веб-приложение для учёта абонементов фитнес-клуба. Основная сущность "
   "предметной области «Абонемент» описана в виде модели Django (`models.Model`) с полями "
   "`client_name`, `membership_type` и `valid_until`. С помощью механизма миграций "
   "(`makemigrations` / `migrate`) автоматически создана таблица в базе данных SQLite.")
md("")
md("Реализованы все операции CRUD через представления: получение списка (`objects.all()`), "
   "получение по id (`get_object_or_404`), создание и редактирование через `MembershipForm` "
   "(`ModelForm`) и удаление через `obj.delete()`. Поиск реализован с помощью фильтра "
   "`client_name__icontains`.")
md("")
md("Для оформления страниц использовано наследование шаблонов (тег `extends`) и включение меню "
   "(тег `include`). Таким образом, общая структура страницы описана один раз в `base.html`, "
   "а каждый шаблон переопределяет только заголовок и содержимое. Работа с формами выполнена "
   "через класс `ModelForm`, что позволило автоматически генерировать поля формы на основе "
   "модели.")

doc.save(OUT)
print("Отчёт сохранён:", OUT)
