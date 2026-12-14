from django.db import models

class Membership(models.Model):
    client_name = models.CharField(max_length=100, verbose_name="ФИО")
    membership_type = models.CharField(max_length=50, verbose_name="Тип абонемента")
    valid_until = models.DateField(verbose_name="Дата окончания")

    class Meta:
        verbose_name = "Абонемент"
        verbose_name_plural = "Абонементы"
        permissions = [
            ("can_search", "Может выполнять поиск"),
        ]

    def __str__(self):
        return self.client_name
