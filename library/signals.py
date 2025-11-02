from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils import timezone
from .models import BorrowRequest


@receiver(pre_save, sender=BorrowRequest)
def handle_borrow_request_status_change(sender, instance, **kwargs):
    """
    Handle automatic book count updates when borrow request status changes
    """
    if instance.pk:  # Only for existing instances
        try:
            old_instance = BorrowRequest.objects.get(pk=instance.pk)
            
            # If status changed from PENDING to APPROVED
            if old_instance.status == 'PENDING' and instance.status == 'APPROVED':
                if instance.book.available_copies > 0:
                    instance.book.available_copies -= 1
                    instance.book.save()
                    instance.approved_at = timezone.now()
                else:
                    raise ValueError("Book is not available")
            
            # If status changed from APPROVED to RETURNED
            elif old_instance.status == 'APPROVED' and instance.status == 'RETURNED':
                instance.book.available_copies += 1
                instance.book.save()
                instance.returned_at = timezone.now()
                
        except BorrowRequest.DoesNotExist:
            pass