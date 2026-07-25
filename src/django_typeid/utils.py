class TypeIDUrlConverter:
    """A reusable Django 'custom path converter' class for TypeIDs.

    This class should not be used directly. Rather, use the `get_url_converter()`
    helper below.

    Reference: https://docs.djangoproject.com/en/5.2/topics/http/urls/#registering-custom-path-converters
    """

    def __new__(cls, regex, *args, **kwargs):
        instance = super(TypeIDUrlConverter, cls).__new__(cls, *args, **kwargs)
        instance.regex = regex
        return instance

    def to_python(self, value):
        return value

    def to_url(self, value):
        return value


def get_url_converter(model, field_name):
    """Returns a Django path-converter class for `field_name` on `model`.

    Register the result with `django.urls.register_converter` so that only valid
    ids for that field match in your URL patterns. See "Registering URLs" in the
    README for example usage.
    """
    field = model._meta.get_field(field_name)
    return lambda: TypeIDUrlConverter(field.re_pattern)
