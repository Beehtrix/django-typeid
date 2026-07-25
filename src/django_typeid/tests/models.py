from django.core.exceptions import ValidationError
from django.db import models

from django_typeid import TypeIDField

# The nil UUID, as rendered by a field with the prefix "ex".
NIL_ID = "ex_00000000000000000000000000"


def reject_nil(value):
    """Test validator: rejects the nil id."""
    if value == NIL_ID:
        raise ValidationError("the nil id is not allowed", code="nil")


class TypeIDModel(models.Model):
    """A model that uses a TypeID as its primary key."""

    id = TypeIDField("prefix", primary_key=True)


class TypeIDModel_NoPrefix(models.Model):
    id = TypeIDField(primary_key=True)


class TypeIDModel_WithCustomValidator(models.Model):
    id = TypeIDField("ex", primary_key=True, validators=[reject_nil])
