# from django.shortcuts import render
# from app.models import *

# # Create your views here.
# def home_page(request):
#     return render(request,'home.html')

# def menu_page(request):
#     return render(request,'menu.html')

# def about_page(request):
#     return render(request,'about.html')

# def gallery_page(request):
#     return render(request,'gallery.html')

# def product_page(request):
#     p = menu.objects.all()
#     return render(request,'product.html',{'p':p})

# def menu_detail(request,id):
#     e = menu.objects.get(id=id)
#     return render(request,'menu_detail.html',{'e':e})

# def success_page(request):
#     return render(request,'success.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from app.models import *

# Create your views here.
def home_page(request):
    return render(request,'home.html')

def menu_page(request):
    return render(request,'menu.html')

def about_page(request):
    return render(request,'about.html')

def gallery_page(request):
    return render(request,'gallery.html')

def product_page(request):
    query = request.GET.get('q')
    if query:
        query = query.strip()
        p = menu.objects.filter(menu_name__icontains=query)
    else:
        p = menu.objects.all()
    return render(request,'product.html',{'p':p})

def menu_detail(request, id):
    e = menu.objects.get(id=id)
    if request.method == 'POST':
        order = Order.objects.create(
            product=e,
            order_email=request.POST.get('email'),
            order_number=request.POST.get('number'),
            order_date=request.POST.get('date'),
        )
        return redirect('success', id=order.id)
    return render(request,'menu_detail.html',{'e':e})


def success_page(request, id):
    order = Order.objects.get(id=id)
    return render(request, 'success.html', {'order': order})

def contact_page(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message'),
        )
        messages.success(request, "Message sent successfully!")
        return redirect('contact')
    return render(request,'contact.html')