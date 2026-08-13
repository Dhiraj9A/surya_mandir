from django.urls import path
from . import views


urlpatterns = [

    # =========================================================
    # WEBSITE
    # =========================================================

    path("", views.index, name="home"),
    path("about-us/", views.about_us, name="about_us"),
    path("history/", views.history, name="history"),
    path("surya-dev/", views.surya_dev, name="surya_dev"),
    path("gallery/", views.gallery, name="gallery"),
    path("pooja/", views.pooja, name="pooja"),
    path("festivals/", views.festivals, name="festivals"),
    path("news/", views.news, name="news"),
    path("news/<int:id>/", views.news_detail, name="news_detail"),
    path("donation/", views.donation, name="donation"),
    path("contact/", views.contact, name="contact"),


    # =========================================================
    # ADMIN DASHBOARD
    # =========================================================

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),


    # =========================================================
    # GALLERY MANAGEMENT
    # =========================================================

    path(
        "dashboard/gallery/",
        views.gallery_list,
        name="gallery_list"
    ),

    path(
        "dashboard/gallery/add/",
        views.gallery_add,
        name="gallery_add"
    ),

    path(
        "dashboard/gallery/edit/<int:pk>/",
        views.gallery_edit,
        name="gallery_edit"
    ),

    path(
        "dashboard/gallery/delete/<int:pk>/",
        views.gallery_delete,
        name="gallery_delete"
    ),


    # =========================================================
    # VIDEO MANAGEMENT
    # =========================================================

    path(
        "dashboard/videos/",
        views.admin_videos,
        name="admin_videos"
    ),

    path(
        "dashboard/videos/add/",
        views.admin_video_add,
        name="admin_video_add"
    ),

    path(
        "dashboard/videos/edit/<int:id>/",
        views.admin_video_edit,
        name="admin_video_edit"
    ),

    path(
        "dashboard/videos/delete/<int:id>/",
        views.admin_video_delete,
        name="admin_video_delete"
    ),


    # =========================================================
    # NEWS MANAGEMENT
    # =========================================================

    path(
        "dashboard/news/",
        views.news_list,
        name="news_list"
    ),

    path(
        "dashboard/news/add/",
        views.news_add,
        name="news_add"
    ),

    path(
        "dashboard/news/edit/<int:id>/",
        views.news_edit,
        name="news_edit"
    ),

    path(
        "dashboard/news/delete/<int:id>/",
        views.news_delete,
        name="news_delete"
    ),


    # =========================================================
    # USER MANAGEMENT
    # =========================================================

    path(
        "dashboard/users/",
        views.users_list,
        name="users_list"
    ),

    path(
        "dashboard/users/<int:id>/role/",
        views.user_role_change,
        name="user_role_change"
    ),


# =====================================================
# DONATION RECORDS
# =====================================================

path(
    "dashboard/donations/",
    views.donation_list,
    name="donation_list"
),

path(
    "dashboard/donations/add/",
    views.donation_add,
    name="donation_add"
),

path(
    "dashboard/donations/update/<int:id>/",
    views.donation_update,
    name="donation_update"
),

path(
    "dashboard/donations/delete/<int:id>/",
    views.donation_delete,
    name="donation_delete"
),






    # =========================================================
    # AUTHENTICATION
    # =========================================================

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.user_login,
        name="login"
    ),

    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),
]