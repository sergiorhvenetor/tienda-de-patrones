from decimal import Decimal
from django.conf import settings
from patterns.models import Pattern

class Cart:
    def __init__(self, request):
        """
        Initialize the cart.
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # save an empty cart in the session
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, pattern, quantity=1, override_quantity=False):
        """
        Add a product to the cart or update its quantity.
        """
        pattern_id = str(pattern.id)
        if pattern_id not in self.cart:
            self.cart[pattern_id] = {'quantity': 0,
                                     'price': str(pattern.price)}
        if override_quantity:
            self.cart[pattern_id]['quantity'] = quantity
        else:
            self.cart[pattern_id]['quantity'] += quantity
        self.save()

    def save(self):
        # mark the session as "modified" to make sure it gets saved
        self.session.modified = True

    def remove(self, pattern):
        """
        Remove a product from the cart.
        """
        pattern_id = str(pattern.id)
        if pattern_id in self.cart:
            del self.cart[pattern_id]
            self.save()

    def __iter__(self):
        """
        Iterate over the items in the cart and get the products
        from the database.
        """
        pattern_ids = self.cart.keys()
        # get the product objects and add them to the cart
        patterns = Pattern.objects.filter(id__in=pattern_ids)

        cart = self.cart.copy()
        for pattern in patterns:
            cart[str(pattern.id)]['pattern'] = pattern

        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        """
        Count all items in the cart.
        """
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def clear(self):
        # remove cart from session
        del self.session[settings.CART_SESSION_ID]
        self.save()
