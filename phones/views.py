from django.shortcuts import render, redirect

from phones.models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    template = 'catalog.html'
    phones_data = Phone.objects.all()

    if 'sort' in request.GET:
        sort = request.GET['sort']
        if sort == 'name':
            phones_data = phones_data.order_by('name')
        elif sort == 'min_price':
            phones_data = phones_data.order_by('price')
        elif sort == 'max_price':
            phones_data = phones_data.order_by('-price')
    
    context = {
        'phones': phones_data
    }

    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    phone_data = Phone.objects.get(slug=slug)

    context = {
        'phone': phone_data
    }

    return render(request, template, context)
