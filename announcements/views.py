from django.shortcuts import render, get_object_or_404
from .models import Announcement

def list_announcements(request):
    announcements = Announcement.objects.all()
    return render(request, 'announcements/list.html', {'announcements': announcements})

def detail_announcement(request, id):
    announcement = get_object_or_404(Announcement, id=id)
    return render(request, 'announcements/detail.html', {'announcement': announcement})
