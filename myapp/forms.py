from django import forms
from .models import Student
import re

class RegistrationForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput()
    )

    class Meta:
        model = Student
        fields = ['username', 'email', 'mobile', 'password']

    def clean_username(self):
        username = self.cleaned_data['username']

        pattern = r'^[a-z0-9_]+$'

        if not re.match(pattern, username):
            raise forms.ValidationError(
                "Only lowercase letters, digits and underscore allowed"
            )

        return username

    def clean_email(self):
        email = self.cleaned_data['email']

        pattern = r'^[a-zA-Z0-9._%+-]+@gmail\.com$'

        if not re.match(pattern, email):
            raise forms.ValidationError(
                "Enter valid Gmail address"
            )

        return email

    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']

        if not re.match(r'^[0-9]{10}$', mobile):
            raise forms.ValidationError(
                "Mobile number must be 10 digits"
            )

        return mobile

    def clean_password(self):
        password = self.cleaned_data['password']

        pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'

        if not re.match(pattern, password):
            raise forms.ValidationError(
                "Password must contain uppercase, lowercase, digit and special symbol"
            )

        return password