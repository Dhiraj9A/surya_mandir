from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import (
    User,
    Gallery,
    Video,
    News,
    Festival,
    Puja,
    Donation,
    DonationSetting,
    Contact,
)


# =========================================================
# REGISTRATION FORM
# =========================================================

class RegisterForm(UserCreationForm):

    full_name = forms.CharField(
        max_length=150,
        required=True,
        label="Full Name",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your full name",
            }
        ),
    )

    email = forms.EmailField(
        required=True,
        label="Email Address",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your email",
            }
        ),
    )

    phone = forms.CharField(
        max_length=15,
        required=True,
        label="Phone Number",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter phone number",
            }
        ),
    )

    address = forms.CharField(
        required=True,
        label="Address",
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your address",
                "rows": 3,
            }
        ),
    )

    profile_image = forms.ImageField(
        required=False,
        label="Profile Image",
        widget=forms.ClearableFileInput(
            attrs={
                "class": "form-control",
                "accept": "image/*",
            }
        ),
    )


    password1 = forms.CharField(
        required=True,
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your password",
            }
        ),
    )
    password2 = forms.CharField(
        required=True,
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your password",
            }
        ),
    )
    class Meta:
        model = User

        fields = [
            "username",
            "full_name",
            "email",
            "phone",
            "address",
            "profile_image",
            "password1",
            "password2",
        ]

        widgets = {
            "username": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Choose a username",
                }
            ),
        }

    def save(self, commit=True):

        user = super().save(commit=False)

        user.role = "user"

        if commit:
            user.save()

        return user


# =========================================================
# GALLERY FORM
# =========================================================

class GalleryForm(forms.ModelForm):

    class Meta:
        model = Gallery

        fields = [
            "title",
            "image",
            "description",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter gallery title",
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter description",
                    "rows": 5,
                }
            ),
        }


# =========================================================
# VIDEO FORM
# =========================================================

class VideoForm(forms.ModelForm):

    class Meta:
        model = Video

        fields = [
            "title",
            "youtube_url",
            "thumbnail",
            "description",
            "status",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "जैसे - सूर्य मंदिर गुलाबझरी दर्शन",
                }
            ),

            "youtube_url": forms.URLInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "https://www.youtube.com/watch?v=...",
                }
            ),

            "thumbnail": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Video के बारे में जानकारी लिखें...",
                    "rows": 5,
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }


# =========================================================
# NEWS FORM
# =========================================================

class NewsForm(forms.ModelForm):

    class Meta:
        model = News

        fields = [
            "title",
            "content",
            "image",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter news title",
                }
            ),

            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter news content",
                    "rows": 7,
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),
        }


# =========================================================
# FESTIVAL FORM
# =========================================================

class FestivalForm(forms.ModelForm):

    class Meta:
        model = Festival

        fields = [
            "name",
            "description",
            "image",
            "date",
        ]

        widgets = {

            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Festival Name",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Festival Description",
                    "rows": 5,
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),

            "date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
        }


# =========================================================
# PUJA & AARTI FORM
# =========================================================

class PujaForm(forms.ModelForm):

    class Meta:
        model = Puja

        fields = [
            "name",
            "time",
            "description",
        ]

        widgets = {

            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Puja / Aarti Name",
                }
            ),

            "time": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "जैसे - सुबह 6:00 बजे",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Description",
                    "rows": 5,
                }
            ),
        }


# =========================================================
# DONATION FORM
# =========================================================

class DonationForm(forms.ModelForm):

    class Meta:
        model = Donation

        fields = [
            "donor_name",
            "phone",
            "email",
            "address",
            "amount",
            "payment_mode",
            "transaction_id",
            "message",
            "status",
        ]

        widgets = {

            "donor_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter donor name",
                }
            ),

            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter phone number",
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter email address",
                }
            ),

            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter donor address",
                    "rows": 3,
                }
            ),

            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter donation amount",
                    "step": "0.01",
                    "min": "0",
                }
            ),

            "payment_mode": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "transaction_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter transaction ID",
                }
            ),

            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter donor message",
                    "rows": 4,
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }


# =========================================================
# DONATION SETTING FORM
# =========================================================

class DonationSettingForm(forms.ModelForm):

    class Meta:
        model = DonationSetting

        fields = [
            "title",
            "description",
            "upi_id",
            "qr_code",
            "bank_name",
            "account_holder",
            "account_number",
            "ifsc_code",
            "is_active",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter donation title",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter donation description",
                    "rows": 4,
                }
            ),

            "upi_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "example@upi",
                }
            ),

            "qr_code": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),

            "bank_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter bank name",
                }
            ),

            "account_holder": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter account holder name",
                }
            ),

            "account_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter account number",
                }
            ),

            "ifsc_code": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter IFSC code",
                }
            ),

            "is_active": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }


# =========================================================
# CONTACT FORM
# =========================================================

class ContactForm(forms.ModelForm):

    class Meta:
        model = Contact

        fields = [
            "address",
            "mobile",
            "email",
            "map_url",
        ]

        widgets = {

            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Temple Address",
                    "rows": 4,
                }
            ),

            "mobile": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Mobile Number",
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Email Address",
                }
            ),

            "map_url": forms.URLInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Google Map URL",
                }
            ),
        }