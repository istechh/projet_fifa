from django.shortcuts import render
from rest_framework import viewsets
from .serializers import ProduitSerializer,UtilisateurSerializer,CommandeSerializer
from .models import Produit,Utilisateur,Commande

class ProduitViewset(viewsets.ModelViewSet):
    queryset=Produit.objects.all()
    serializer_class=ProduitSerializer


class UtilisateurViewset(viewsets.ModelViewSet):
     queryset=Utilisateur.objects.all()
     serializer_class=UtilisateurSerializer


class CommandeViewset(viewsets.ModelViewSet):
     queryset=Commande.objects.all()
     serializer_class=CommandeSerializer




