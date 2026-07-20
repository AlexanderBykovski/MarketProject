from django.shortcuts import render

# Create your views here.
def render_shop(request):
    return render(
        request = request,
        template_name = "shop_app/shop.html"
        )