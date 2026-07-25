from . import fields


def monkey_patch_drf():
    """Monkey-patch Django Rest Framework to be aware of `TypeIDField`.

    Instructs DRF to treat the field like a `CharField`. It is safe to call this
    more than once.
    """
    from rest_framework.fields import CharField
    from rest_framework.serializers import ModelSerializer

    ModelSerializer.serializer_field_mapping[fields.TypeIDField] = CharField
