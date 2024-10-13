from datetime import date

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE)
    first_name = models.CharField(max_length=50, null=True)
    last_name = models.CharField(max_length=50, null=True)
    phone_number = models.CharField(max_length=11, null=True)
    email = models.CharField(max_length=50, null=True)
    city = models.CharField(max_length=50, null=True)
    address = models.TextField(null=True)


class SPECIES():
    DOG = 'dog'
    CAT = 'cat'
    BIRD = 'bird'
    HAMSTER = 'hamster'
    OTHER = 'other'

SPECIES_CHOICES = [(SPECIES.DOG, SPECIES.DOG),
                   (SPECIES.CAT, SPECIES.CAT),
                   (SPECIES.BIRD, SPECIES.BIRD),
                   (SPECIES.HAMSTER, SPECIES.HAMSTER),
                   (SPECIES.OTHER, SPECIES.OTHER)]

class Pet(models.Model):
    name = models.CharField(max_length=100, blank=False)
    owner = models.ForeignKey(User, related_name='pets', on_delete=models.CASCADE)
    species = models.CharField(choices=SPECIES_CHOICES, default=SPECIES.DOG, max_length=100)
    breed = models.CharField(max_length=150)
    birth = models.DateTimeField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created']
    
    def get_age(self):
        today = date.today()
        age = today.year - self.birth_date.year - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        return age
    
    def __str__(self) -> str:
        return self.name
    


class SERVICE_TYPE():
    PET_SITTING = 'pet sitting'
    BOARDING = 'boarding'
    WALKING = 'walking'
    TRAINING = 'training'

SERVICE_TYPE_CHOICES = [(SERVICE_TYPE.PET_SITTING, SERVICE_TYPE.PET_SITTING),
                        (SERVICE_TYPE.BOARDING, SERVICE_TYPE.BOARDING),
                        (SERVICE_TYPE.WALKING, SERVICE_TYPE.WALKING),
                        (SERVICE_TYPE.TRAINING, SERVICE_TYPE.TRAINING),]

class REQUEST_STATE():
    UNASSIGNED = 'unassigned'
    CANCELLED = 'cancelled'
    ASSIGNED = 'assigned'
    IN_PROGRESS = 'in progress'
    COMPLETED = 'completed'

REQUEST_STATE_CHOICES = [(REQUEST_STATE.UNASSIGNED, REQUEST_STATE.UNASSIGNED),
                    (REQUEST_STATE.CANCELLED, REQUEST_STATE.CANCELLED),
                    (REQUEST_STATE.ASSIGNED, REQUEST_STATE.ASSIGNED),
                    (REQUEST_STATE.IN_PROGRESS, REQUEST_STATE.IN_PROGRESS),
                    (REQUEST_STATE.COMPLETED, REQUEST_STATE.COMPLETED)]

class SittingRequest(models.Model):
    
    service_type = models.CharField(choices=SERVICE_TYPE_CHOICES, default=SERVICE_TYPE.WALKING, max_length=100)
    client = models.ForeignKey(User, related_name='requests', on_delete=models.CASCADE)
    provider = models.ForeignKey(User, related_name='jobs', on_delete=models.CASCADE, null=True)
    state = models.CharField(choices=REQUEST_STATE_CHOICES, default=REQUEST_STATE.UNASSIGNED, max_length=100)
    start = models.DateTimeField()
    end = models.DateTimeField()
    description = models.CharField(max_length=1000, null=True)
    created = models.DateTimeField(auto_now_add=True)



class APPLICATION_STATE():
    SENT = 'sent'
    REJECTED = 'rejected'
    ACCEPTED = 'accepted'
    CANCELLED = 'cancelled'

APPLICATION_STATE_CHOICES = [(APPLICATION_STATE.SENT, APPLICATION_STATE.SENT),
                    (APPLICATION_STATE.REJECTED, APPLICATION_STATE.REJECTED),
                    (APPLICATION_STATE.ACCEPTED, APPLICATION_STATE.ACCEPTED)]

class Application(models.Model):

    request = models.ForeignKey(SittingRequest, related_name='applications', on_delete=models.CASCADE)
    provider = models.ForeignKey(User, related_name='applications', on_delete=models.CASCADE)
    message = models.CharField(max_length=1000)
    price = models.PositiveIntegerField()
    state = models.CharField(choices=APPLICATION_STATE_CHOICES, default=APPLICATION_STATE.SENT, max_length=100)
    created = models.DateTimeField(auto_now_add=True)

class Review(models.Model):

    reviewer = models.ForeignKey(User, related_name='reviews_written', on_delete=models.CASCADE)
    reviewee = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    request = models.ForeignKey(SittingRequest, related_name='review', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    review = models.TextField(null=True)
