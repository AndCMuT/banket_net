from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    full_name = models.CharField(
        max_length=150,
        verbose_name="Полное имя"
        )
    phone = models.CharField(max_length=20)
        

class Hall(models.Model):
    CATEGORY_HALL = [
        ('hall', 'зал'),
        ('restaurant', 'ресторан'),
        ('summer patio', 'летняя веранда'),
        ('closed patio', 'закрытая веранда'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(
        max_length=100,
        choices=CATEGORY_HALL,
    )

    def __str__(self):
        return self.name

class Booking(models.Model):
    
    PAYMENT_METHOD_CHOICES = [
        ('card', 'Банковская карта'),
        ('cash', 'Наличные'),
    ]

    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('planed','Банкет назначен'),
        ('completed','Банкет завершён'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE
    )
    hall = models.ForeignKey(
        Hall, on_delete=models.PROTECT,
        verbose_name="Банкетный зал"
    )

    date = models.DateField(
        verbose_name='Дата бронирования'
    )

    payment_method = models.CharField(
        choices=PAYMENT_METHOD_CHOICES,
        max_length=20,
        default='card',
    )

    status = models.CharField(
        choices=STATUS_CHOICES,
        max_length=20,
        default='new'
    )

    review = models.TextField(
        max_length=300,
        blank=True
    )

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return f'Заявка №{self.pk}'

    