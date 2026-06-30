from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=255)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()  
    image = models.ImageField(upload_to='produits/', blank=True, null=True)

    def __str__(self):
        return self.nom


class Utilisateur(models.Model):
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    age = models.IntegerField()
    localite = models.CharField(max_length=255)

    def __str__(self):
        return self.prenom


class Commande(models.Model):
    produits = models.ManyToManyField(Produit)  
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)
    quantite = models.IntegerField() 

    def __str__(self):
        return f"Commande de {self.utilisateur}"