from .models import ApplicantPage

def applicant_pages(request):
    return {
        'applicant_pages': ApplicantPage.objects.all().order_by('order')
    }
