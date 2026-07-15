from django.shortcuts import redirect, render

from .forms import AdmissionForm


def apply_view(request):
    if request.method == "POST":
        form = AdmissionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("admissions:success")
    else:
        form = AdmissionForm()
    return render(request, "admissions/apply.html", {"form": form})


def success_view(request):
    return render(request, "admissions/success.html")
