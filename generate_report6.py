# -*- coding: utf-8 -*-
"""Генерация отчёта по Лабораторной работе №6 (Аутентификация и авторизация)."""
import os
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = r"C:\Users\10020\fitness_club"
APP = os.path.join(BASE, "memberships")
TPL = os.path.join(APP, "templates")
SHOTS = os.path.join(BASE, "screenshots6")
OUT = r"C:\Users\10020\Downloads\Лабораторная работа №6-Чжао Линьчао.docx"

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


def shot(number, caption, filename):
    md("**Рисунок %d — %s**" % (number, caption))
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(os.path.join(SHOTS, filename), width=Inches(6.0))
    md("")


# ================= ШАПКА =================
md("# Лабораторная работа №6")
md("")
md("**Тема:** Аутентификация и авторизация в Django")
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
md("- Освоить основы работы с механизмами аутентификации и авторизации в Django.")
md("- Научиться ограничивать доступ к представлениям с помощью декораторов.")
md("- Научиться показывать элементы интерфейса в зависимости от прав пользователя.")
md("- Научиться создавать пользователей и группы с различными правами.")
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
md("**Отличие от лабораторной работы №5:** в работе №5 все страницы были доступны любому "
   "посетителю. В данной работе добавлены механизмы аутентификации и авторизации: доступ к "
   "страницам имеют только авторизованные пользователи, а операции создания, редактирования, "
   "удаления и поиска доступны только пользователям с соответствующими правами.")
md("")
md("### 2.2 Описание сущности")
md("")
md("Основная сущность — **Абонемент (Membership)**.")
md("")
md("### 2.3 Разрешения сущности")
md("")
md("Для сущности заданы стандартные разрешения Django (создание, изменение, удаление, "
   "просмотр), а также дополнительное разрешение поиска:")
md("")
md("| Разрешение | Название | Описание |")
md("|---|---|---|")
md("| add_membership | Может добавлять абонемент | Создание записей |")
md("| change_membership | Может изменять абонемент | Редактирование записей |")
md("| delete_membership | Может удалять абонемент | Удаление записей |")
md("| view_membership | Может просматривать абонемент | Просмотр записей |")
md("| can_search | Может выполнять поиск | Дополнительное разрешение поиска |")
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
md("**Пояснение:** в классе `Meta` задано дополнительное разрешение `can_search`, а стандартные "
   "разрешения (`add`, `change`, `delete`, `view`) создаются Django автоматически для каждой модели.")
md("")
md("### 3.2 Миграции")
md("")
code_block("bash", "python manage.py makemigrations\npython manage.py migrate")
md("")
md("После миграции разрешение `can_search` добавлено в таблицу разрешений.")
md("")
md("---")
md("")

# ================= 4. КОД =================
md("## 4. Код описания маршрутов, представлений, форм")
md("")
md("### 4.1 Формы (memberships/forms.py)")
md("")
code_block("python", read(os.path.join(APP, "forms.py")))
md("")
md("### 4.2 Представления с декораторами доступа (memberships/views.py)")
md("")
md("Доступ к представлениям ограничен декораторами `@login_required` и `@permission_required`. "
   "Список и детали требуют разрешения `view_membership`, создание — `add_membership`, "
   "редактирование — `change_membership`, удаление — `delete_membership`. Поиск выполняется "
   "только при наличии разрешения `can_search`.")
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
md("### 4.5 Настройки аутентификации (fitness_project/settings.py, фрагмент)")
md("")
code_block("python",
           "LOGIN_URL = 'login'\n"
           "LOGIN_REDIRECT_URL = 'membership_list'\n"
           "LOGOUT_REDIRECT_URL = 'login'")
md("")
md("### 4.6 Регистрация модели в админ-панели (memberships/admin.py)")
md("")
code_block("python", read(os.path.join(APP, "admin.py")))
md("")
md("---")
md("")

# ================= 5. ПОЛЬЗОВАТЕЛИ И ГРУППЫ =================
md("## 5. Создание пользователей и групп")
md("")
md("Созданы две группы с различными правами и два пользователя:")
md("")
code_block("python",
           "from django.contrib.auth.models import User, Group, Permission\n"
           "from django.contrib.contenttypes.models import ContentType\n"
           "from memberships.models import Membership\n"
           "\n"
           "ct = ContentType.objects.get_for_model(Membership)\n"
           "\n"
           "# Группа «Менеджеры» — все права\n"
           "managers, _ = Group.objects.get_or_create(name='Менеджеры')\n"
           "managers.permissions.set(Permission.objects.filter(content_type=ct))\n"
           "\n"
           "# Группа «Пользователи» — только просмотр\n"
           "viewers, _ = Group.objects.get_or_create(name='Пользователи')\n"
           "viewers.permissions.set([Permission.objects.get(\n"
           "    codename='view_membership', content_type=ct)])\n"
           "\n"
           "# Пользователи\n"
           "manager = User.objects.create_user('manager', password='manager12345')\n"
           "manager.groups.add(managers)\n"
           "viewer = User.objects.create_user('viewer', password='viewer12345')\n"
           "viewer.groups.add(viewers)")
md("")
md("---")
md("")

# ================= 6. ШАБЛОНЫ =================
md("## 6. Шаблоны страниц")
md("")
md("### 6.1 Страница входа (templates/memberships/login.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "login.html")))
md("")
md("### 6.2 Меню (templates/menu.html)")
md("")
md("Ссылка «Добавить абонемент» показывается только при наличии разрешения `add_membership`.")
md("")
code_block("html", read(os.path.join(TPL, "menu.html")))
md("")
md("### 6.3 Список абонементов (templates/memberships/membership_list.html)")
md("")
md("Форма поиска показывается только при разрешении `can_search`, а ссылки «Изменить» и "
   "«Удалить» — при соответствующих разрешениях.")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_list.html")))
md("")
md("### 6.4 Детали абонемента (templates/memberships/membership_detail.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_detail.html")))
md("")
md("### 6.5 Форма создания/редактирования (templates/memberships/membership_form.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_form.html")))
md("")
md("### 6.6 Подтверждение удаления (templates/memberships/membership_confirm_delete.html)")
md("")
code_block("html", read(os.path.join(TPL, "memberships", "membership_confirm_delete.html")))
md("")
md("---")
md("")

# ================= 7. СКРИНШОТЫ =================
md("## 7. Скриншоты страниц для пользователей с различными правами")
md("")
md("Приложение доступно по адресу `http://127.0.0.1:8000/memberships/`. Для тестирования "
   "созданы пользователи: `manager` (группа «Менеджеры», все права) и `viewer` (группа "
   "«Пользователи», только просмотр).")
md("")

shot(1, "Страница входа (анонимный пользователь)", "01_login.png")
shot(2, "Список абонементов — manager (поиск и все кнопки доступны)", "02_manager_list.png")
shot(3, "Поиск по ФИО — manager", "03_manager_search.png")
shot(4, "Детали абонемента — manager (кнопки Изменить/Удалить)", "04_manager_detail.png")
shot(5, "Список абонементов — viewer (без поиска и кнопок)", "05_viewer_list.png")
shot(6, "Детали абонемента — viewer (без кнопок Изменить/Удалить)", "06_viewer_detail.png")
shot(7, "Доступ запрещён — viewer пытается создать запись (403)", "07_viewer_forbidden.png")

md("---")
md("")

# ================= 8. ВЫВОДЫ =================
md("## 8. Выводы")
md("")
md("В ходе выполнения лабораторной работы были освоены механизмы аутентификации и авторизации "
   "в Django. Для сущности «Абонемент» заданы стандартные разрешения Django (создание, "
   "изменение, удаление, просмотр), а также дополнительное разрешение поиска `can_search`.")
md("")
md("Доступ к представлениям ограничен декораторами `@login_required` и `@permission_required`: "
   "неавторизованный пользователь перенаправляется на страницу входа, а авторизованный "
   "пользователь без нужного разрешения получает ошибку 403 (Forbidden).")
md("")
md("В шаблонах с помощью конструкции `{% if perms... %}` скрываются элементы, для которых у "
   "пользователя нет прав: ссылка «Добавить абонемент», кнопки «Изменить» и «Удалить», а также "
   "форма поиска. Созданы две группы («Менеджеры» и «Пользователи») и два пользователя с "
   "различными правами, что позволило проверить работу авторизации на практике.")
md("")
md("Дополнительно реализованы страница аутентификации пользователя (на основе `LoginView`) и "
   "форма поиска с отдельным разрешением поиска.")

doc.save(OUT)
print("Отчёт сохранён:", OUT)
