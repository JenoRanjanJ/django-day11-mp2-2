from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import StudentProfile
from courses.models import Enrollment, Progress

@receiver(pre_delete, sender=StudentProfile)
def delete_student_related_data(sender, instance, **kwargs):
    # Delete all student-related progress data
    user = instance.user
    Enrollment.objects.filter(student=user).delete()
    Progress.objects.filter(student=user).delete()