from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('', views.store_home, name='store_home'),
    path("contact/", views.contact_page, name="contact"),
    path("about/", views.about_page, name="about"),
    path("faq/", views.faq_page, name="faq"),
    path("terms/", views.terms_page, name="terms"),
    path("privacy/", views.privacy_page, name="privacy"),
    path("sitemap/", views.sitemap_page, name="sitemap"),
    path("careers/", views.careers_page, name="careers"),
    path("blog/", views.blog_page, name="blog"),
    path("help/", views.help_page, name="help"),
    path("feedback/", views.feedback_page, name="feedback"),
    path("testimonials/", views.testimonials_page, name="testimonials"),
    path("display-home/", views.display_home_template, name="display_home"),
    path("dtl/", views.display_listings_template, name="display_listings"),
    path('set-cookie/', views.set_cookie),
    path('get-cookie/', views.get_cookie),
    path('delete-cookie/', views.delete_cookie),
    path('products/', views.products, name='products'),
]
