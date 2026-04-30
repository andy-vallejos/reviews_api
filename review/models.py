from django.db import models


class Review(models.Model):
    profesor = models.CharField(max_length=100)
    materia = models.CharField(max_length=100)
    comentario = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.profesor} - {self.materia}"
