from django.shortcuts import render

# Create your views here.
from django.db.models import Sum

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import (
    UserProfile,
    CustomerCategory,
    Customer,
    Product,
    Invoice,
    InvoiceItem
)

from .serializers import (
    UserProfileSerializer,
    CustomerCategorySerializer,
    CustomerSerializer,
    ProductSerializer,
    InvoiceSerializer
)

from .permissions import IsAuthorizedUser


class UserProfileViewSet(viewsets.ModelViewSet):

    serializer_class = UserProfileSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        return UserProfile.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )


class CustomerCategoryViewSet(
    viewsets.ModelViewSet
):

    queryset = CustomerCategory.objects.all()

    serializer_class = (
        CustomerCategorySerializer
    )

    permission_classes = [
        IsAuthorizedUser
    ]


class CustomerViewSet(
    viewsets.ModelViewSet
):

    queryset = Customer.objects.all()

    serializer_class = (
        CustomerSerializer
    )

    permission_classes = [
        IsAuthorizedUser
    ]


class ProductViewSet(
    viewsets.ModelViewSet
):

    queryset = Product.objects.all()

    serializer_class = (
        ProductSerializer
    )

    permission_classes = [
        IsAuthorizedUser
    ]


class InvoiceViewSet(
    viewsets.ModelViewSet
):

    queryset = Invoice.objects.all()

    serializer_class = (
        InvoiceSerializer
    )

    permission_classes = [
        IsAuthorizedUser
    ]

    def get_queryset(self):

        return Invoice.objects.select_related(
            "customer",
            "created_by"
        ).prefetch_related(
            "items"
        )

    @action(
        detail=False,
        methods=["get"],
        permission_classes=[
            IsAuthenticated
        ]
    )
    def summary(self, request):

        total_invoices = (
            Invoice.objects.count()
        )

        total_sales = (
            Invoice.objects.aggregate(
                total=Sum("total_amount")
            )["total"] or 0
        )

        total_products_sold = (
            InvoiceItem.objects.aggregate(
                total=Sum("quantity")
            )["total"] or 0
        )

        return Response({
            "total_invoices":
                total_invoices,

            "total_sales":
                total_sales,

            "total_products_sold":
                total_products_sold
        })