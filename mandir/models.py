from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


# =====================================================
# CUSTOM USER
# =====================================================

class User(AbstractUser):

    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("user", "User"),
    )

    full_name = models.CharField(
        max_length=150,
        verbose_name="Full Name"
    )

    phone = models.CharField(
        max_length=15,
        blank=True,
        verbose_name="Phone Number"
    )

    address = models.TextField(
        blank=True,
        verbose_name="Address"
    )

    profile_image = models.ImageField(
        upload_to="users/",
        blank=True,
        null=True,
        verbose_name="Profile Image"
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="user",
        verbose_name="Role"
    )

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        return f"{self.full_name} ({self.username})"


# =====================================================
# GALLERY
# =====================================================

class Gallery(models.Model):

    title = models.CharField(
        max_length=200,
        verbose_name="Title"
    )

    image = models.ImageField(
        upload_to="gallery/",
        verbose_name="Image"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At"
    )

    class Meta:
        verbose_name = "Gallery"
        verbose_name_plural = "Gallery"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


# =====================================================
# VIDEOS
# =====================================================

class Video(models.Model):

    title = models.CharField(
        max_length=200,
        verbose_name="Video Title"
    )

    youtube_url = models.URLField(
        verbose_name="YouTube URL"
    )

    thumbnail = models.ImageField(
        upload_to="videos/",
        blank=True,
        null=True,
        verbose_name="Video Thumbnail"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    status = models.BooleanField(
        default=True,
        verbose_name="Active"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At"
    )

    class Meta:
        verbose_name = "Video"
        verbose_name_plural = "Videos"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


# =====================================================
# NEWS
# =====================================================

class News(models.Model):

    title = models.CharField(
        max_length=250,
        verbose_name="News Title"
    )

    content = models.TextField(
        verbose_name="News Content"
    )

    image = models.ImageField(
        upload_to="news/",
        blank=True,
        null=True,
        verbose_name="Image"
    )

    date = models.DateField(
        auto_now_add=True,
        verbose_name="Date"
    )

    class Meta:
        verbose_name = "News"
        verbose_name_plural = "News"
        ordering = ["-date"]

    def __str__(self):
        return self.title


# =====================================================
# FESTIVAL
# =====================================================

class Festival(models.Model):

    name = models.CharField(
        max_length=200,
        verbose_name="Festival Name"
    )

    description = models.TextField(
        verbose_name="Description"
    )

    image = models.ImageField(
        upload_to="festivals/",
        blank=True,
        null=True,
        verbose_name="Image"
    )

    date = models.DateField(
        blank=True,
        null=True,
        verbose_name="Event Date"
    )

    class Meta:
        verbose_name = "Festival"
        verbose_name_plural = "Festivals"
        ordering = ["date"]

    def __str__(self):
        return self.name


# =====================================================
# PUJA & AARTI
# =====================================================

class Puja(models.Model):

    name = models.CharField(
        max_length=200,
        verbose_name="Puja / Aarti"
    )

    time = models.CharField(
        max_length=100,
        verbose_name="Time"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    class Meta:
        verbose_name = "Puja & Aarti"
        verbose_name_plural = "Puja & Aarti"

    def __str__(self):
        return self.name


# =====================================================
# DONATION SETTINGS
# =====================================================

class DonationSetting(models.Model):

    title = models.CharField(
        max_length=200,
        default="Support the Temple",
        verbose_name="Donation Title"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Donation Description"
    )

    upi_id = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="UPI ID"
    )

    qr_code = models.ImageField(
        upload_to="donation/",
        blank=True,
        null=True,
        verbose_name="QR Code"
    )

    bank_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Bank Name"
    )

    account_holder = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Account Holder Name"
    )

    account_number = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Account Number"
    )

    ifsc_code = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="IFSC Code"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Active"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At"
    )

    class Meta:
        verbose_name = "Donation Setting"
        verbose_name_plural = "Donation Settings"
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title


# =====================================================
# DONATION RECORD
# =====================================================
# =====================================================
# DONATION RECORD
# =====================================================

class Donation(models.Model):

    PAYMENT_MODE_CHOICES = (
        ("cash", "Cash"),
        ("upi", "UPI"),
        ("bank", "Bank Transfer"),
        ("online", "Online"),
        ("other", "Other"),
    )

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    )

    donor_name = models.CharField(
        max_length=150,
        default="Unknown Donor",
        verbose_name="Donor Name"
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Phone Number"
    )

    email = models.EmailField(
        blank=True,
        verbose_name="Email"
    )

    address = models.TextField(
        blank=True,
        verbose_name="Address"
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        verbose_name="Donation Amount"
    )

    payment_mode = models.CharField(
        max_length=20,
        choices=PAYMENT_MODE_CHOICES,
        default="cash",
        verbose_name="Payment Mode"
    )

    transaction_id = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Transaction ID"
    )

    message = models.TextField(
        blank=True,
        verbose_name="Message"
    )

    donation_date = models.DateTimeField(
        default=timezone.now,
        verbose_name="Donation Date"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="completed",
        verbose_name="Status"
    )

    class Meta:
        verbose_name = "Donation"
        verbose_name_plural = "Donations"
        ordering = ["-donation_date"]

    def __str__(self):
        return f"{self.donor_name} - ₹{self.amount}"


# =====================================================
# CONTACT
# =====================================================

class Contact(models.Model):

    address = models.TextField(
        verbose_name="Address"
    )

    mobile = models.CharField(
        max_length=20,
        verbose_name="Mobile Number"
    )

    email = models.EmailField(
        blank=True,
        verbose_name="Email"
    )

    map_url = models.URLField(
        blank=True,
        verbose_name="Google Map URL"
    )

    class Meta:
        verbose_name = "Contact"
        verbose_name_plural = "Contacts"

    def __str__(self):
        return self.address