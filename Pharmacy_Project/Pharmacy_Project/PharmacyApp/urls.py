from django.urls import path,include
from .views import ProductViewSet, OrderListViewSet, RegisterViewSet,LoginViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register('product',ProductViewSet)
router.register('Orders',OrderListViewSet)
router.register('register',RegisterViewSet)





urlpatterns = [
    path('',include(router.urls)),
    path('login/',LoginViewSet.as_view()),
    path('auth/',include('rest_framework.urls')),
]
