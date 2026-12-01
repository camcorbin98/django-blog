from django.views.generic import TemplateView
from django.shortcuts import HttpResponse, render

class HomePageView(TemplateView):
    template_name = "pagesTemplates/home.html"


class AboutPageView(TemplateView):
    template_name = "pagesTemplates/about.html"

# Function Based Views
def contact_page(request):


    contact_info = {
        "name": "Cameron",
        "address": "Something 444, CA",
        "email": "camcorbin98@gmail.com",
    }

    return render(request, "pagesTemplates/contact.html", contact_info)
        