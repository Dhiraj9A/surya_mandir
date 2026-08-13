from urllib.parse import urlparse, parse_qs

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Sum
from .forms import (
    RegisterForm,
    GalleryForm,
    VideoForm,
    NewsForm,
    FestivalForm,
    PujaForm,
    DonationForm,
    DonationSettingForm,
    ContactForm,
)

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
# ADMIN CHECK
# =========================================================

def is_admin_user(user):
    """
    Check whether logged-in user is an admin.

    Superuser OR role='admin' is treated as admin.
    """

    return (
        user.is_authenticated
        and (
            user.is_superuser
            or getattr(user, "role", "") == "admin"
        )
    )


# =========================================================
# YOUTUBE HELPERS
# =========================================================

def get_youtube_id(url):

    if not url:
        return None

    try:

        parsed_url = urlparse(url)

        hostname = (
            parsed_url.hostname or ""
        ).lower()

        path = parsed_url.path.strip("/")

        # =====================================================
        # youtube.com
        # =====================================================

        if "youtube.com" in hostname:

            query = parse_qs(
                parsed_url.query
            )

            # youtube.com/watch?v=VIDEO_ID
            if query.get("v"):
                return query["v"][0]

            # youtube.com/embed/VIDEO_ID
            if path.startswith("embed/"):

                return (
                    path
                    .split("embed/", 1)[1]
                    .split("/")[0]
                )

            # youtube.com/shorts/VIDEO_ID
            if path.startswith("shorts/"):

                return (
                    path
                    .split("shorts/", 1)[1]
                    .split("/")[0]
                )

            # youtube.com/live/VIDEO_ID
            if path.startswith("live/"):

                return (
                    path
                    .split("live/", 1)[1]
                    .split("/")[0]
                )

        # =====================================================
        # youtu.be
        # =====================================================

        if "youtu.be" in hostname:

            if path:

                return path.split("/")[0]

    except Exception:
        return None

    return None


def get_youtube_embed_url(url):

    video_id = get_youtube_id(url)

    if video_id:

        return (
            f"https://www.youtube.com/embed/{video_id}"
        )

    return url


def get_youtube_thumbnail_url(url):

    video_id = get_youtube_id(url)

    if video_id:

        return (
            f"https://img.youtube.com/vi/"
            f"{video_id}/hqdefault.jpg"
        )

    return None


# =========================================================
# REGISTER
# =========================================================

def register(request):

    if request.method == "POST":

        form = RegisterForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            messages.success(
                request,
                "Registration successful."
            )

            return redirect("home")

    else:

        form = RegisterForm()

    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )


# =========================================================
# LOGIN
# =========================================================

def user_login(request):

    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()

        password = request.POST.get(
            "password",
            ""
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            # ADMIN
            if (
                user.is_superuser
                or getattr(user, "role", "") == "admin"
            ):

                return redirect("dashboard")

            # NORMAL USER
            return redirect("home")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(
        request,
        "login.html"
    )


# =========================================================
# LOGOUT
# =========================================================

def user_logout(request):

    logout(request)

    messages.success(
        request,
        "You have been logged out successfully."
    )

    return redirect("login")


# =========================================================
# ADMIN DASHBOARD
# =========================================================

@login_required(login_url="login")
def dashboard(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to access the dashboard."
        )

        return redirect("home")

    context = {

        "user_count":
            User.objects.count(),

        "gallery_count":
            Gallery.objects.count(),

        "video_count":
            Video.objects.count(),

        "news_count":
            News.objects.count(),

        "festival_count":
            Festival.objects.count(),

        "puja_count":
            Puja.objects.count(),

        "donation_count":
            Donation.objects.count(),

        "contact_count":
            Contact.objects.count(),

    }

    return render(
        request,
        "admin/dashboard.html",
        context
    )


# =========================================================
# USER MANAGEMENT
# =========================================================

@login_required(login_url="login")
def users_list(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to access user management."
        )

        return redirect("home")

    users = (
        User.objects
        .all()
        .order_by("-date_joined")
    )

    context = {

        "users":
            users,

        "total_users":
            users.count(),

        "admin_count":
            users.filter(
                role="admin"
            ).count(),

        "normal_user_count":
            users.filter(
                role="user"
            ).count(),

    }

    return render(
        request,
        "admin/users/list.html",
        context
    )


# =========================================================
# CHANGE USER ROLE
# =========================================================

@login_required(login_url="login")
def user_role_change(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to change user roles."
        )

        return redirect("home")

    user = get_object_or_404(
        User,
        id=id
    )

    if request.method == "POST":

        new_role = request.POST.get(
            "role"
        )

        if new_role not in [
            "admin",
            "user"
        ]:

            messages.error(
                request,
                "Invalid role selected."
            )

            return redirect(
                "users_list"
            )

        # Prevent changing own role
        if user.id == request.user.id:

            messages.error(
                request,
                "You cannot change your own role."
            )

            return redirect(
                "users_list"
            )

        user.role = new_role

        user.save(
            update_fields=["role"]
        )

        messages.success(
            request,
            f"{user.username}'s role changed "
            f"to {new_role.title()}."
        )

    return redirect(
        "users_list"
    )


# =========================================================
# GALLERY LIST
# =========================================================

@login_required(login_url="login")
def gallery_list(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to access gallery management."
        )

        return redirect("home")

    galleries = (
        Gallery.objects
        .all()
        .order_by("-created_at")
    )

    return render(
        request,
        "admin/gallery/list.html",
        {
            "galleries": galleries
        }
    )


# =========================================================
# ADD GALLERY
# =========================================================

@login_required(login_url="login")
def gallery_add(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to add gallery images."
        )

        return redirect("home")

    if request.method == "POST":

        form = GalleryForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Gallery image added successfully."
            )

            return redirect(
                "gallery_list"
            )

    else:

        form = GalleryForm()

    return render(
        request,
        "admin/gallery/add.html",
        {
            "form": form
        }
    )


# =========================================================
# EDIT GALLERY
# =========================================================

@login_required(login_url="login")
def gallery_edit(request, pk):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to edit gallery images."
        )

        return redirect("home")

    gallery = get_object_or_404(
        Gallery,
        pk=pk
    )

    if request.method == "POST":

        form = GalleryForm(
            request.POST,
            request.FILES,
            instance=gallery
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Gallery image updated successfully."
            )

            return redirect(
                "gallery_list"
            )

    else:

        form = GalleryForm(
            instance=gallery
        )

    return render(
        request,
        "admin/gallery/edit.html",
        {
            "form": form,
            "gallery": gallery
        }
    )


# =========================================================
# DELETE GALLERY
# =========================================================

@login_required(login_url="login")
def gallery_delete(request, pk):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to delete gallery images."
        )

        return redirect("home")

    gallery = get_object_or_404(
        Gallery,
        pk=pk
    )

    if request.method == "POST":

        if gallery.image:

            gallery.image.delete(
                save=False
            )

        gallery.delete()

        messages.success(
            request,
            "Gallery image deleted successfully."
        )

    return redirect(
        "gallery_list"
    )


# =========================================================
# VIDEO LIST
# =========================================================

@login_required(login_url="login")
def admin_videos(request):

    if not is_admin_user(request):

        messages.error(
            request,
            "You are not authorized to access video management."
        )

        return redirect("home")

    videos = (
        Video.objects
        .all()
        .order_by("-created_at")
    )

    for video in videos:

        video.youtube_thumbnail = (
            get_youtube_thumbnail_url(
                video.youtube_url
            )
        )

        video.youtube_embed_url = (
            get_youtube_embed_url(
                video.youtube_url
            )
        )

    return render(
        request,
        "admin/videos/list.html",
        {
            "videos": videos
        }
    )


# =========================================================
# ADD VIDEO
# =========================================================

@login_required(login_url="login")
def admin_video_add(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to add videos."
        )

        return redirect("home")

    if request.method == "POST":

        form = VideoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Video added successfully."
            )

            return redirect(
                "admin_videos"
            )

    else:

        form = VideoForm()

    return render(
        request,
        "admin/videos/add.html",
        {
            "form": form
        }
    )


# =========================================================
# EDIT VIDEO
# =========================================================

@login_required(login_url="login")
def admin_video_edit(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to edit videos."
        )

        return redirect("home")

    video = get_object_or_404(
        Video,
        id=id
    )

    if request.method == "POST":

        form = VideoForm(
            request.POST,
            request.FILES,
            instance=video
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Video updated successfully."
            )

            return redirect(
                "admin_videos"
            )

    else:

        form = VideoForm(
            instance=video
        )

    return render(
        request,
        "admin/videos/edit.html",
        {
            "form": form,
            "video": video
        }
    )


# =========================================================
# DELETE VIDEO
# =========================================================

@login_required(login_url="login")
def admin_video_delete(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to delete videos."
        )

        return redirect("home")

    video = get_object_or_404(
        Video,
        id=id
    )

    if request.method == "POST":

        if hasattr(video, "thumbnail"):

            if video.thumbnail:

                video.thumbnail.delete(
                    save=False
                )

        video.delete()

        messages.success(
            request,
            "Video deleted successfully."
        )

    return redirect(
        "admin_videos"
    )


# =========================================================
# NEWS LIST
# =========================================================

@login_required(login_url="login")
def news_list(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to access news management."
        )

        return redirect("home")

    news_items = (
        News.objects
        .all()
        .order_by("-date")
    )

    return render(
        request,
        "admin/news/list.html",
        {
            "news_items": news_items
        }
    )


# =========================================================
# ADD NEWS
# =========================================================

@login_required(login_url="login")
def news_add(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to add news."
        )

        return redirect("home")

    if request.method == "POST":

        form = NewsForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "News added successfully."
            )

            return redirect(
                "news_list"
            )

    else:

        form = NewsForm()

    return render(
        request,
        "admin/news/add.html",
        {
            "form": form
        }
    )


# =========================================================
# EDIT NEWS
# =========================================================

@login_required(login_url="login")
def news_edit(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to edit news."
        )

        return redirect("home")

    news_item = get_object_or_404(
        News,
        id=id
    )

    if request.method == "POST":

        form = NewsForm(
            request.POST,
            request.FILES,
            instance=news_item
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "News updated successfully."
            )

            return redirect(
                "news_list"
            )

    else:

        form = NewsForm(
            instance=news_item
        )

    return render(
        request,
        "admin/news/edit.html",
        {
            "form": form,
            "news": news_item
        }
    )


# =========================================================
# DELETE NEWS
# =========================================================

@login_required(login_url="login")
def news_delete(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to delete news."
        )

        return redirect("home")

    news_item = get_object_or_404(
        News,
        id=id
    )

    if request.method == "POST":

        if news_item.image:

            news_item.image.delete(
                save=False
            )

        news_item.delete()

        messages.success(
            request,
            "News deleted successfully."
        )

    return redirect(
        "news_list"
    )


# =========================================================
# HOME
# =========================================================

def index(request):

    gallery_items = (
        Gallery.objects
        .all()
        .order_by("-created_at")[:8]
    )

    video_items = (
        Video.objects
        .filter(status=True)
        .order_by("-created_at")[:6]
    )

    news_items = (
        News.objects
        .all()
        .order_by("-date")[:5]
    )

    festival_items = (
        Festival.objects
        .all()
        .order_by("date")[:6]
    )

    puja_items = (
        Puja.objects
        .all()[:10]
    )

    donation_items = (
        Donation.objects
        .filter(status="completed")
        .order_by("-donation_date")[:3]
    )

    donation_setting = (
        DonationSetting.objects
        .filter(is_active=True)
        .order_by("-updated_at")
        .first()
    )

    contact_items = (
        Contact.objects
        .all()[:1]
    )

    # YouTube data
    for video in video_items:

        video.youtube_thumbnail = (
            get_youtube_thumbnail_url(
                video.youtube_url
            )
        )

        video.youtube_embed_url = (
            get_youtube_embed_url(
                video.youtube_url
            )
        )

    context = {

        "gallery_items":
            gallery_items,

        "videos":
            video_items,

        "news_items":
            news_items,

        "festival_items":
            festival_items,

        "puja_items":
            puja_items,

        "donation_items":
            donation_items,

        "donation_setting":
            donation_setting,

        "contact_items":
            contact_items,
    }

    return render(
        request,
        "index.html",
        context
    )


# =========================================================
# ABOUT
# =========================================================

def about_us(request):
    return render(
        request,
        "about.html"
    )


# =========================================================
# HISTORY
# =========================================================

def history(request):

    return render(
        request,
        "history.html"
    )


# =========================================================
# SURYA DEV
# =========================================================

def surya_dev(request):

    return render(
        request,
        "surya-dev.html"
    )


# =========================================================
# PUBLIC GALLERY
# =========================================================

def gallery(request):

    gallery_items = (
        Gallery.objects
        .all()
        .order_by("-created_at")
    )

    video_items = (
        Video.objects
        .filter(status=True)
        .order_by("-created_at")
    )

    # YouTube thumbnail + embed URL
    for video in video_items:

        video.youtube_thumbnail = (
            get_youtube_thumbnail_url(
                video.youtube_url
            )
        )

        video.youtube_embed_url = (
            get_youtube_embed_url(
                video.youtube_url
            )
        )



    return render(
        request,
        "gallery.html",
        {
            "gallery_items":
                gallery_items,
            "videos": video_items,
        }
    )

# =========================================================
# VIDEO LIST
# =========================================================

@login_required(login_url="login")
def admin_videos(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to access video management."
        )

        return redirect("home")

    videos = (
        Video.objects
        .all()
        .order_by("-created_at")
    )

    # YouTube thumbnail + embed URL
    for video in videos:

        video.youtube_thumbnail = (
            get_youtube_thumbnail_url(
                video.youtube_url
            )
        )

        video.youtube_embed_url = (
            get_youtube_embed_url(
                video.youtube_url
            )
        )

    return render(
        request,
        "admin/videos/list.html",
        {
            "videos": videos
        }
    )


# =========================================================
# ADD VIDEO
# =========================================================

@login_required(login_url="login")
def admin_video_add(request):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to add videos."
        )

        return redirect("home")

    if request.method == "POST":

        form = VideoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            video = form.save()

            # Optional thumbnail handling
            if hasattr(video, "thumbnail"):

                if video.youtube_url:

                    thumbnail_url = (
                        get_youtube_thumbnail_url(
                            video.youtube_url
                        )
                    )

                    video.youtube_thumbnail = thumbnail_url

            messages.success(
                request,
                "Video added successfully."
            )

            return redirect(
                "admin_videos"
            )

    else:

        form = VideoForm()

    return render(
        request,
        "admin/videos/add.html",
        {
            "form": form
        }
    )


# =========================================================
# EDIT VIDEO
# =========================================================

@login_required(login_url="login")
def admin_video_edit(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to edit videos."
        )

        return redirect("home")

    video = get_object_or_404(
        Video,
        id=id
    )

    if request.method == "POST":

        form = VideoForm(
            request.POST,
            request.FILES,
            instance=video
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Video updated successfully."
            )

            return redirect(
                "admin_videos"
            )

    else:

        form = VideoForm(
            instance=video
        )

    video.youtube_thumbnail = (
        get_youtube_thumbnail_url(
            video.youtube_url
        )
    )

    video.youtube_embed_url = (
        get_youtube_embed_url(
            video.youtube_url
        )
    )

    return render(
        request,
        "admin/videos/edit.html",
        {
            "form": form,
            "video": video
        }
    )


# =========================================================
# DELETE VIDEO
# =========================================================

@login_required(login_url="login")
def admin_video_delete(request, id):

    if not is_admin_user(request.user):

        messages.error(
            request,
            "You are not authorized to delete videos."
        )

        return redirect("home")

    video = get_object_or_404(
        Video,
        id=id
    )

    if request.method == "POST":

        # Delete uploaded thumbnail if model has it
        if hasattr(video, "thumbnail"):

            if video.thumbnail:

                video.thumbnail.delete(
                    save=False
                )

        video.delete()

        messages.success(
            request,
            "Video deleted successfully."
        )

    return redirect(
        "admin_videos"
    )


# =========================================================
# PUJA & AARTI
# =========================================================

def pooja(request):

    puja_items = (
        Puja.objects
        .all()
    )

    return render(
        request,
        "pooja.html",
        {
            "puja_items":
                puja_items
        }
    )


# =========================================================
# FESTIVALS
# =========================================================

def festivals(request):

    festival_items = (
        Festival.objects
        .all()
        .order_by("date")
    )

    return render(
        request,
        "festivals.html",
        {
            "festival_items":
                festival_items
        }
    )



# =========================================================
# NEWS
# =========================================================

def news(request):

    news_items = (
        News.objects
        .all()
        .order_by("-date")
    )

    return render(
        request,
        "news.html",
        {
            "news_items":
                news_items
        }
    )


# =========================================================
# NEWS DETAIL
# =========================================================

def news_detail(request, id):

    news_item = get_object_or_404(
        News,
        id=id
    )

    return render(
        request,
        "news-detail.html",
        {
            "news":
                news_item
        }
    )


# =========================================================
# DONATION
# =========================================================

def donation(request):

    donation_setting = (
        DonationSetting.objects
        .filter(is_active=True)
        .order_by("-updated_at")
        .first()
    )

    return render(
        request,
        "donation.html",
        {
            "donation_setting":
             donation_setting
        }
    )



# =====================================================
# DONATION LIST
# =====================================================

@login_required(login_url="login")
def donation_list(request):

    if not is_admin_user(request.user):
        messages.error(
            request,
            "You are not authorized to manage donations."
        )
        return redirect("home")

    donations = Donation.objects.all().order_by("-donation_date")

    total_donations = donations.count()

    completed_donations = donations.filter(
        status="completed"
    ).count()

    pending_donations = donations.filter(
        status="pending"
    ).count()

    cancelled_donations = donations.filter(
        status="cancelled"
    ).count()

    completed_amount = sum(
        donation.amount
        for donation in donations
        if donation.status == "completed"
    )

    context = {
        "donations": donations,
        "total_donations": total_donations,
        "completed_donations": completed_donations,
        "pending_donations": pending_donations,
        "cancelled_donations": cancelled_donations,
        "completed_amount": completed_amount,
    }

    return render(
        request,
        "admin/donations/list.html",
        context
    )


# =====================================================
# ADD DONATION
# =====================================================

@login_required(login_url="login")
def donation_add(request):

    if not is_admin_user(request.user):
        messages.error(
            request,
            "You are not authorized to add donations."
        )
        return redirect("home")

    if request.method == "POST":

        donor_name = request.POST.get(
            "donor_name",
            ""
        ).strip()

        if not donor_name:
            messages.error(
                request,
                "Donor name is required."
            )
            return redirect("donation_add")

        Donation.objects.create(
            donor_name=donor_name,
            phone=request.POST.get("phone", "").strip(),
            email=request.POST.get("email", "").strip(),
            address=request.POST.get("address", "").strip(),
            amount=request.POST.get("amount", 0) or 0,
            payment_mode=request.POST.get(
                "payment_mode",
                "cash"
            ),
            transaction_id=request.POST.get(
                "transaction_id",
                ""
            ).strip(),
            message=request.POST.get(
                "message",
                ""
            ).strip(),
            donation_date=request.POST.get(
                "donation_date"
            ) or timezone.now(),
            status=request.POST.get(
                "status",
                "completed"
            ),
        )

        messages.success(
            request,
            "Donation added successfully."
        )

        return redirect("donation_list")

    return render(
        request,
        "admin/donations/add.html"
    )


# =====================================================
# UPDATE DONATION
# =====================================================

@login_required(login_url="login")
def donation_update(request, id):

    if not is_admin_user(request.user):
        messages.error(
            request,
            "You are not authorized to update donations."
        )
        return redirect("home")

    donation = get_object_or_404(
        Donation,
        id=id
    )

    if request.method == "POST":

        donor_name = request.POST.get(
            "donor_name",
            ""
        ).strip()

        if not donor_name:
            messages.error(
                request,
                "Donor name is required."
            )
            return redirect(
                "donation_update",
                id=id
            )

        donation.donor_name = donor_name
        donation.phone = request.POST.get(
            "phone",
            ""
        ).strip()

        donation.email = request.POST.get(
            "email",
            ""
        ).strip()

        donation.address = request.POST.get(
            "address",
            ""
        ).strip()

        donation.amount = request.POST.get(
            "amount",
            0
        ) or 0

        donation.payment_mode = request.POST.get(
            "payment_mode",
            "cash"
        )

        donation.transaction_id = request.POST.get(
            "transaction_id",
            ""
        ).strip()

        donation.message = request.POST.get(
            "message",
            ""
        ).strip()

        donation.status = request.POST.get(
            "status",
            "completed"
        )

        donation.save()

        messages.success(
            request,
            "Donation updated successfully."
        )

        return redirect("donation_list")

    return render(
        request,
        "admin/donations/edit.html",
        {
            "donation": donation
        }
    )


# =====================================================
# DELETE DONATION
# =====================================================

@login_required(login_url="login")
def donation_delete(request, id):

    if not is_admin_user(request.user):
        messages.error(
            request,
            "You are not authorized to delete donations."
        )
        return redirect("home")

    donation = get_object_or_404(
        Donation,
        id=id
    )

    if request.method == "POST":

        donation.delete()

        messages.success(
            request,
            "Donation deleted successfully."
        )

        return redirect("donation_list")

    return render(
        request,
        "admin/donations/delete.html",
        {
            "donation": donation
        }
    )


# =========================================================
# CONTACT
# =========================================================

def contact(request):

    contact_items = (
        Contact.objects
        .all()
    )

    return render(
        request,
        "contact.html",
        {
            "contact_items":
                contact_items
        }
    )
