from django.shortcuts import render

from django.shortcuts import render, get_object_or_404, redirect
from items.models import Item
from .models import Trade

def create_trade(request, item_id):
    item_requested = get_object_or_404(Item, id=item_id)

    if request.method == "POST":
        item_offered_id = request.POST.get("item_offered")
        item_offered = Item.objects.get(id=item_offered_id)

        trade = Trade.objects.create(
            item_requested=item_requested,
            item_offered=item_offered,
            requester=request.user,
            owner=item_requested.owner
        )
        return redirect('trade_list')

    user_items = Item.objects.filter(owner=request.user)
    return render(request, 'trades/create_trade.html', {
        'item': item_requested,
        'user_items': user_items
    })


def trade_list(request):
    trades = Trade.objects.filter(owner=request.user)
    return render(request, 'trades/trade_list.html', {'trades': trades})
