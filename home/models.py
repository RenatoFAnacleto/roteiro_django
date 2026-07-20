from django.db import models

# Create your models here.
class Mensagem(models.Model):
    titulo = models.CharField(max_length=120)
    conteudo = models.TextField()
    autor = models.CharField(max_length = 80, default = "Anônimo")
    escrita_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mensagem"
        verbose_name_plural = "Mensagens"
        ordering = ["-escrita_em"]

    def __str__(self):
        return self.titulo