from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from patterns.models import Pattern
from .cart import Cart

@require_POST
def cart_add(request, pattern_id):
    cart = Cart(request)
    pattern = get_object_or_404(Pattern, id=pattern_id)
    cart.add(pattern=pattern)
    return redirect('cart:cart_detail')

@require_POST
def cart_remove(request, pattern_id):
    cart = Cart(request)
    pattern = get_object_or_404(Pattern, id=pattern_id)
    cart.remove(pattern)
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/detail.html', {'cart': cart})
