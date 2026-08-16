from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    UserProfileViewSet,
    CustomerCategoryViewSet,
    CustomerViewSet,
    ProductViewSet,
    InvoiceViewSet
)


router = DefaultRouter()

router.register(
    "profile",
    UserProfileViewSet,
    basename="profile"
)

router.register(
    "customer-categories",
    CustomerCategoryViewSet
)

router.register(
    "customers",
    CustomerViewSet
)

router.register(
    "products",
    ProductViewSet
)

router.register(
    "invoices",
    InvoiceViewSet
)


urlpatterns = [
    path(
        "",
        include(router.urls)
    ),
]