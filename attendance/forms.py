from django import forms

from .models import Attendance


class AttendanceMarkForm(forms.Form):
    """One row per student; teacher picks a date once and a status per student."""
    date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))


class SingleAttendanceStatusForm(forms.Form):
    """Used inline per-student row when marking attendance in bulk."""
    student_id = forms.IntegerField(widget=forms.HiddenInput())
    status = forms.ChoiceField(choices=Attendance.Status.choices, widget=forms.RadioSelect)
