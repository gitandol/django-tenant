from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=30)
    sobrenome = models.CharField(max_length=255)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} {self.sobrenome}'