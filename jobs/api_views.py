from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny

from .models import JobOffer
from .serializers import JobOfferSerializer


class JobOfferListAPIView(ListAPIView):
    serializer_class = JobOfferSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        return JobOffer.objects.filter(is_active=True)


class JobOfferDetailAPIView(RetrieveAPIView):
    serializer_class = JobOfferSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        return JobOffer.objects.filter(is_active=True)
