from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuViewSet, create_order
router = DefaultRouter()
router.register("menu", MenuViewSet)
urlpatterns = [path("", include(router.urls)), path("create-order/", create_order)]
