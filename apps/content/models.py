from django.db import models
from apps.abstraction.base_model import BaseModel


class Gallery(BaseModel):
    image = models.ImageField(upload_to="gallery/")
    is_active = models.BooleanField(default=True)

    def __bool__(self):
        return self.is_active