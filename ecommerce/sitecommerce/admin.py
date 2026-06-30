from django.contrib import admin
from .models import Produit,Utilisateur,Commande
# Register your models here.
admin.site.register([Produit,Utilisateur,Commande])
