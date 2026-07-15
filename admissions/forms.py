from django import forms

from .models import Admission


class AdmissionForm(forms.ModelForm):
    class Meta:
        model = Admission
        fields = [
            "course", "full_name", "father_name", "cnic", "phone", "email",
            "gender", "address", "previous_qualification", "profile_photo",
        ]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }
