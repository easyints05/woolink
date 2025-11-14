from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

# optional home page view (you can edit later)
def home(request):
    return render(request, 'home.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # home route
    path('', include('main.urls')),  # include your accounts URLs here
]
