from django.shortcuts import render


# Create your views here.
def signup_view(request):
    return render(request, "account/signup.html")


def test(request):
    return render(request, "account/test.html")
