from django.db import models
from .base_model import BaseModel


class Comment(BaseModel):
    post = models.ForeignKey("webapp.Post", related_name='comments',  on_delete=models.CASCADE)
    text = models.TextField(max_length=200, verbose_name='Comment')
    author = models.ForeignKey("accounts.InstagramUser",
                               on_delete=models.CASCADE,
                               related_name='comments',
                               verbose_name="Автор")

    class Meta:
        db_table = 'comments'
        verbose_name = "comment"
        verbose_name_plural = "comments"

