from django.urls import path
from rest_framework_nested import routers
from .views import (
    PreEnregistrementViewSet,
)


router = routers.DefaultRouter()

router.register('preregistre', PreEnregistrementViewSet, basename='preregistre')




urlpatterns = []+router.urls