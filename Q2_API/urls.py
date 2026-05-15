# Q2: URL routes for shopping cart related APIs

from django.urls import path
from . import views


urlpatterns = [

    # --- Cart APIs ---

    path("cart/items/", views.cart_items),
    # POST   /cart/items/ -> Add a product to the cart

    path("cart/", views.cart),
    # GET    /cart/ -> Fetch all items in the cart
    # DELETE /cart/ -> Clear the entire cart

    path("cart/items/<int:product_id>/", views.cart_item),
    # PUT    /cart/items/<id>/ -> Update product quantity
    # DELETE /cart/items/<id>/ -> Remove product from cart

    path("cart/coupon/", views.cart_coupon),
    # POST /cart/coupon/ -> Apply coupon or discount code


    # --- Address APIs ---

    path("addresses/", views.addresses),
    # POST /addresses/ -> Add a new delivery address
    # GET  /addresses/ -> Fetch saved addresses


    # --- Checkout & Order APIs ---

    path("checkout/", views.checkout),
    # POST /checkout/ -> Validate inventory and pricing before checkout

    path("orders/", views.orders),
    # POST /orders/ -> Create a new order

    path("orders/<str:order_id>/", views.order_detail),
    # GET /orders/<id>/ -> Fetch order details

    path("orders/<str:order_id>/cancel/", views.cancel_order),
    # POST /orders/<id>/cancel/ -> Cancel an existing order

]
