from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Item

def home(request):
    items = Item.objects.all()
    total_value = sum((item.i_price or 0) * (item.i_quantity or 0) for item in items)
    return render(request, 'home.html', {'items': items, 'total_value': total_value})

def create_item(request):
    if request.method == 'POST':
        i_id = request.POST.get('i_id')
        i_name = request.POST.get('i_name')
        i_category = request.POST.get('i_category')
        i_price = request.POST.get('i_price')
        i_quantity = request.POST.get('i_quantity')
        Item.objects.create(i_id=i_id, i_name=i_name, i_category=i_category, i_price=i_price, i_quantity=i_quantity)
        return redirect('home')
    return render(request, 'create_item.html')

def update_item(request, item_id):
    # Get the item object or return 404 if not found
    item = get_object_or_404(Item, i_id=item_id)
    
    if request.method == 'POST':
        # Update the item with new values from the form
        item.i_name = request.POST.get('i_name')
        item.i_category = request.POST.get('i_category')
        item.i_price = request.POST.get('i_price')
        item.i_quantity = request.POST.get('i_quantity')
        item.save()
        return redirect('home')  # Or redirect to item detail page
    
    # If GET request, render the update form with existing item data
    context = {'item': item}
    return render(request, 'update_item.html', context)


# Delete item
def delete_item(request, item_id):
    item = get_object_or_404(Item, i_id=item_id)
    
    if request.method == 'POST':
        item.delete()
        # Redirect to item list page, NOT stay on delete page
        return redirect('home')  # Change this to your actual item list view name
    
    # For GET request, show confirmation
    return render(request, 'home.html', {'item': item})
