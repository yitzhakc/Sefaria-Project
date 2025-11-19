from django.urls import re_path
from django.http import HttpResponseRedirect
import reader.views as reader_views


static_pages = [];

site_urlpatterns = [
    re_path(r'^$', reader_views.home, name="home"),
    # re_path(r'^(%s)/?$' % "|".join(static_pages), reader_views.serve_static),
]

