from django import forms

class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput, min_length=6, label="Password")

    def clean_email(self):
        email = self.cleaned_data["email"]
        if email.endswith("@gmail.com"):
            raise forms.ValidationError("Gmail emails are not allowed.")
        return email
