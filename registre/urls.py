from django.urls import path
from rest_framework_nested import routers
from .views import (
    ProvinceViewSet,
    CommuneViewSet,
    CollineViewSet,
    AgentTerrainViewSet
)


router = routers.DefaultRouter()

router.register('province', ProvinceViewSet, basename='province')
router.register('commune', CommuneViewSet, basename='commune')
router.register('colline', CollineViewSet, basename='colline')
router.register('angent-terrain', AgentTerrainViewSet, basename='angent-terrain')



urlpatterns = []+router.urls