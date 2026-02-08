from django.db import models
from django.db.models import CharField, TextField, DateTimeField

class Artiles(models.Model):
    title = CharField('Название', max_length=50)
    anons = CharField('Анонс', max_length= 250)
    full_text = TextField('Статья')
    date = DateTimeField('Дата публикации')

    def __str__(self):
        return f"Новость: {self.title}"
    
    def get_absolute_url(self):
        return f'/news/{self.id}'
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'