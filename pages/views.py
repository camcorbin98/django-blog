from django.views.generic import TemplateView
from django.shortcuts import HttpResponse, render

class HomePageView(TemplateView):
    template_name = "pagesTemplates/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(context)
        context["name"] = "Cameron Corbin"
        context["email"] = "lrenteria@sdgku.edu"
        context["address"] = "Something 444, AZ"
        print(context)
        return context

    def printing_names(*args):
        pass

   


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
        