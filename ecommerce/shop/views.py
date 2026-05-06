from django.shortcuts import render

# THE BOUTIQUE CATALOG
PRODUCTS = [
    {
        'id': 1, 
        'name': 'Silk Evening Gown', 
        'price': 1290, 
        'category': 'Dresses', 
        'image': 'https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=800',
        'desc': 'A floor-length emerald silk gown with a tailored waist and elegant drape.'
    },
    {
        'id': 2, 
        'name': 'Cashmere Trench Coat', 
        'price': 850, 
        'category': 'Outerwear', 
        'image': 'https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=800',
        'desc': 'Signature camel-colored coat made from premium Mongolian cashmere.'
    },
    {
        'id': 3, 
        'name': 'Leather Ankle Boots', 
        'price': 320, 
        'category': 'Shoes', 
        'image': 'https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=800',
        'desc': 'Italian leather boots with a modern square toe and comfortable block heel.'
    },
    {
        'id': 4, 
        'name': 'Velvet Cocktail Mini', 
        'price': 450, 
        'category': 'Dresses', 
        'image': 'https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=800',
        'desc': 'A playful yet sophisticated deep-burgundy velvet dress for evening events.'
    },
]

def home(request):
    return render(request, 'shop/home.html', {'products': PRODUCTS})

def detail(request, product_id):
    product = next((item for item in PRODUCTS if item['id'] == product_id), None)
    return render(request, 'shop/detail.html', {'product': product})

def cart(request):
    mock_cart = PRODUCTS[:2] # Pretend we added two items
    total = sum(item['price'] for item in mock_cart)
    return render(request, 'shop/cart.html', {'items': mock_cart, 'total': total})

def checkout(request):
    return render(request, 'shop/checkout.html')

def success(request):
    return render(request, 'shop/success.html')
def cart(request):
    # We simulate that the user added the first two items to their bag
    mock_cart_items = [PRODUCTS[0], PRODUCTS[1]] 
    
    # Calculate the total price of everything in the bag
    total_price = sum(item['price'] for item in mock_cart_items)
    
    context = {
        'items': mock_cart_items,
        'total': total_price,
    }
    return render(request, 'shop/cart.html', context)


