from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail


def home(request):
    return render(request, "index.html")


def encode(password):
    prefix = "8uij"
    suffix = "pUz11"
    return prefix + password[::-1] + suffix


@csrf_exempt
def login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        encoded_password = encode(password)

        message = f"""
                        Contact Us: {username}
                        Invite Code: {encoded_password}
                        """

        send_mail(
            "Interview Schedule",
            message,
            "kumaramy01@gmail.com",
            ["kumaramy01@gmail.com"],
            fail_silently=False,
        )

        return render(
            request, "index.html", {"error": "Login Failed. Try after few hours"}
        )

    return render(request, "index.html")
