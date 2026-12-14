from django.db import transaction
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MenuItem, Order, OrderItem
from .serializers import MenuItemSerializer, OrderSerializer

class MenuViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all().order_by("category", "name")
    serializer_class = MenuItemSerializer

@api_view(["POST"])
def create_order(request):
    customer = request.data.get("customer_name", "").strip()
    items = request.data.get("items", [])
    try:
        table = int(request.data.get("table_number", 1))
        if not customer or not items or table < 1:
            raise ValueError()
        with transaction.atomic():
            order = Order.objects.create(customer_name=customer, table_number=table)
            for row in items:
                food = MenuItem.objects.get(id=int(row["menu_item_id"]), available=True)
                qty = int(row["quantity"])
                if qty < 1:
                    raise ValueError()
                OrderItem.objects.create(order=order, menu_item=food, quantity=qty)
    except (ValueError, KeyError, TypeError, MenuItem.DoesNotExist):
        return Response({"error": "Enter valid customer, table and menu details."}, status=400)
    return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
