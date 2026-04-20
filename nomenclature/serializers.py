from rest_framework import serializers
from .models import secteur
 
class SecteurSerializer(serializers.ModelSerializer):
    class Meta:
        model = secteur
        fields = '__all__'