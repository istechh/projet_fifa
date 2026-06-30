from rest_framework import serializers
from .models import Produit,Utilisateur,Commande

class ProduitSerializer(serializers.ModelSerializer):
    class Meta:
        model=Produit
        fields='__all__'
class UtilisateurSerializer(serializers.ModelSerializer):
    class Meta:
        model=Utilisateur
        fields='__all__'

class CommandeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Commande
        fields='__all__'
