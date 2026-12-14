"""Команда создания демонстрационных пользователей, групп и данных.

Запуск:  python manage.py setup_demo
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType

from memberships.models import Membership


class Command(BaseCommand):
    help = "Создаёт демо-пользователей, группы и примеры данных"

    def handle(self, *args, **options):
        ct = ContentType.objects.get_for_model(Membership)

        # Группа «Менеджеры» — все права на сущность
        managers, _ = Group.objects.get_or_create(name="Менеджеры")
        managers.permissions.set(Permission.objects.filter(content_type=ct))

        # Группа «Пользователи» — только просмотр
        viewers, _ = Group.objects.get_or_create(name="Пользователи")
        viewers.permissions.set([
            Permission.objects.get(codename="view_membership", content_type=ct),
        ])

        # Пользователи
        manager, _ = User.objects.get_or_create(username="manager")
        manager.set_password("manager12345")
        manager.groups.set([managers])
        manager.save()

        viewer, _ = User.objects.get_or_create(username="viewer")
        viewer.set_password("viewer12345")
        viewer.groups.set([viewers])
        viewer.save()

        # Примеры данных
        if not Membership.objects.exists():
            Membership.objects.bulk_create([
                Membership(
                    client_name="Иванов Иван Иванович",
                    membership_type="Годовой",
                    valid_until="2026-12-31",
                ),
                Membership(
                    client_name="Петрова Анна Сергеевна",
                    membership_type="Месячный",
                    valid_until="2026-11-30",
                ),
                Membership(
                    client_name="Сидоров Пётр",
                    membership_type="Разовый",
                    valid_until="2026-12-15",
                ),
            ])

        self.stdout.write(self.style.SUCCESS(
            "Готово. Пользователи: manager/manager12345 (все права), "
            "viewer/viewer12345 (только просмотр)."
        ))
