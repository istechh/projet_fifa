from rest_framework.routers import DefaultRouter
from sitecommerce.views import ProduitViewset,UtilisateurViewset,CommandeViewset

router=DefaultRouter()
router.register(r'produit',ProduitViewset)
router.register(r'user',UtilisateurViewset)
router.register(r'commande',CommandeViewset)
urlpatterns=router.urls