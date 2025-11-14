from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView, CreateView, DeleteView
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

from .forms import ProductForm
from .models import Product, Category


def user_login(request):
    error = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('/admin/')  # admin panelga
            else:
                return redirect(reverse_lazy('home'))  # oddiy user index
        else:
            error = "Login yoki parol noto‘g‘ri yoki foydalanuvchi yo‘q!"

    return render(request, 'login.html', {'error': error})


def user_logout(request):
    logout(request)
    return redirect('login')

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # AGAR admin bo‘lsa → admin panelga yuboramiz
            if user.username == "admin":
                return redirect("/admin/")

            # Oddiy user bo‘lsa → home sahifaga
            return redirect("home")

        else:
            return render(request, "login.html", {
                "error": "Login yoki parol noto‘g‘ri!"
            })

    return render(request, "login.html")


# --- /LOGIN QISMI ---


class HomeProducts(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = 'products'

    extra_context = {
        'title': 'Barcha mahsulotlar',
        'category': Category.objects.all()
    }


class ByCategory(ListView):
    model = Product
    template_name = 'category.html'
    context_object_name = 'products'

    def get_queryset(self):
        category_id = self.kwargs["category_id"]
        return Product.objects.filter(category_id=category_id)


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'add_news.html'
    success_url = reverse_lazy('home')


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "edit_news.html"
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'pk'


class ProductDeleteView(DeleteView):
    model = Product
    success_url = reverse_lazy('home')

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.delete()
        return redirect(self.success_url)
