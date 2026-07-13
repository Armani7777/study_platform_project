from __future__ import annotations

from django.db import models


class BaseModel(models.Model):
    """Abstract base with timezone-aware audit timestamps."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
