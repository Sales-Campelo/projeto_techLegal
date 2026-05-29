from rest_framework import serializers
from .models import LegalCase

class LegalCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = LegalCase
        fields = '__all__'
        
    # Método customizado de validação. 
    # O DRF procura automaticamente por métodos com o padrão 'validate_<nome_do_campo>'
    def validate_case_number(self, value):
        if len(value) < 7:
            # Se a regra for quebrada, levantamos um erro amigável que o DRF transforma em JSON
            raise serializers.ValidationError("O número do processo é muito curto. Deve ter no mínimo 7 caracteres.")
        
        # Se a regra for obedecida, devolvemos o valor limpo para ser salvo
        return value