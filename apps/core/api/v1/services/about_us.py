from apps.core.models import (
    AboutUs,
    Management,
    History
)
from apps.core.api.v1.serializers.about_us import (
    AboutUsSerializer,
    ManagementSerializer,
    HistorySerializer,
)
from apps.users.models import (
    Club,
    Student,

)
class AboutUsService:
    def __init__(self,request):
        self.request = request

    def get_about_us(self,*args,**kwargs):
        about = AboutUs.objects.first()
        serializer = AboutUsSerializer(
            about,
            context={
                'request': self.request,
                'clubs': Club.objects.count(),
                'students': Student.objects.count(),
            }
        )
        return serializer.data