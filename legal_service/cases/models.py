from django.db import models

class LegalCase(models.Model):
    # Definindo as colunas da nossa tabela de processos
    case_number = models.CharField(max_length=50, unique=True)
    client_name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    # Este método diz como o processo deve ser lido se o imprimirmos no terminal
    def __str__(self):
        return f"Processo: {self.case_number} - Cliente: {self.client_name}"