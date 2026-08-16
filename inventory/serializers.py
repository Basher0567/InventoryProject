from rest_framework import serializers

from .models import (
    User,
    UserProfile,
    CustomerCategory,
    Customer,
    Product,
    Invoice,
    InvoiceItem
)


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
        ]


class UserProfileSerializer(serializers.ModelSerializer):

    user = UserSerializer(
        read_only=True
    )

    class Meta:
        model = UserProfile

        fields = [
            "id",
            "user",
            "phone",
            "address",
        ]

    def validate_phone(self, value):

        if value and not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits."
            )

        return value


class CustomerCategorySerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = CustomerCategory
        fields = "__all__"

    def validate_name(self, value):

        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Category name is too short."
            )

        return value


class CustomerSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = Customer
        fields = "__all__"

    def validate_phone(self, value):

        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits."
            )

        return value


class ProductSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = Product
        fields = "__all__"

    def validate_price(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than 0."
            )

        return value

    def validate_quantity(self, value):

        if value < 0:
            raise serializers.ValidationError(
                "Quantity cannot be negative."
            )

        return value


class InvoiceItemSerializer(
    serializers.ModelSerializer
):

    subtotal = serializers.ReadOnlyField()

    class Meta:
        model = InvoiceItem

        fields = [
            "id",
            "product",
            "quantity",
            "price",
            "subtotal",
        ]

    def validate_quantity(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than 0."
            )

        return value


class InvoiceSerializer(
    serializers.ModelSerializer
):

    items = InvoiceItemSerializer(
        many=True
    )

    class Meta:
        model = Invoice

        fields = [
            "id",
            "customer",
            "created_by",
            "invoice_date",
            "total_amount",
            "items",
        ]

        read_only_fields = [
            "created_by",
            "invoice_date",
            "total_amount",
        ]

    def create(self, validated_data):

        items_data = validated_data.pop(
            "items"
        )

        invoice = Invoice.objects.create(
            created_by=self.context[
                "request"
            ].user,
            **validated_data
        )

        total = 0

        for item_data in items_data:

            item = InvoiceItem.objects.create(
                invoice=invoice,
                **item_data
            )

            total += item.subtotal

            product = item.product

            product.quantity -= item.quantity

            product.save()

        invoice.total_amount = total

        invoice.save()

        return invoice