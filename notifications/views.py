from django.shortcuts import render, redirect
from .models import Notification


def notification_list(request):
    notifications = Notification.objects.all().order_by('-created_at')
    unread_count = Notification.objects.filter(is_read=False).count()

    return render(request, "notificatons.html", {
        "notifications": notifications,
        "unread_count": unread_count
    })


def mark_as_read(request, notification_id):
    notification = Notification.objects.get(id=notification_id)
    notification.is_read = True
    notification.save()
    return redirect('notifications')


def mark_all_read(request):
    Notification.objects.filter(is_read=False).update(is_read=True)
    return redirect('notifications')