# Changelog

## Current version (in development)

## v0.9.1 (2026-08-05)

* Misc: Add homepage URLs to package metadata.
* Misc: Update examples.

## v0.9.0 (2026-07-25)

* First release. Provides `TypeIDField`, a [TypeID](https://github.com/jetify-com/typeid)-compatible Django model field (UUIDv7 in Crockford base32 with a lowercase snake_case prefix) backed by a `UUIDField` column, validated against the TypeID spec's official conformance vectors.
* Also provides the `uuid7()` generator, the `get_url_converter()` path-converter helper, and the `monkey_patch_drf()` helper for Django REST Framework.
* The field was developed in [django-spicy-id](https://github.com/mik3y/django-spicy-id) and is released here as a standalone package, carrying none of that library's integer-backed field types.
