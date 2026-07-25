"""Base conversion tests.

Adapted from `django.utils.baseconv` which bears the following license:

    Copyright (c) 2010 Guilherme Gondim. All rights reserved.
    Copyright (c) 2009 Simon Willison. All rights reserved.
    Copyright (c) 2002 Drew Perttula. All rights reserved.

    License:
      Python Software Foundation License version 2

    See the file "LICENSE" for terms & conditions for usage, and a DISCLAIMER OF
    ALL WARRANTIES.

    This Baseconv distribution contains no GNU General Public Licensed (GPLed)
    code so it may be used in proprietary projects just like prior ``baseconv``
    distributions.

    All trademarks referenced herein are property of their respective holders.
"""

from unittest import TestCase

from django_typeid.baseconv import BaseConverter, base32_crockford


class TestBaseConv(TestCase):
    def test_roundtrip(self):
        nums = [-(10**10), 10**10, 2**128 - 1, *range(-100, 100)]
        for i in nums:
            self.assertEqual(i, base32_crockford.decode(base32_crockford.encode(i)))

    def test_base32_crockford(self):
        # Alphabet omits the ambiguous letters i, l, o, u.
        self.assertEqual("16j", base32_crockford.encode(1234))
        self.assertEqual(1234, base32_crockford.decode("16j"))
        self.assertNotIn("i", base32_crockford.digits)
        self.assertNotIn("l", base32_crockford.digits)
        self.assertNotIn("o", base32_crockford.digits)
        self.assertNotIn("u", base32_crockford.digits)

    def test_base11(self):
        base11 = BaseConverter("0123456789-", sign="$")
        self.assertEqual("-22", base11.encode(1234))
        self.assertEqual(1234, base11.decode("-22"))
        self.assertEqual("$-22", base11.encode(-1234))
        self.assertEqual(-1234, base11.decode("$-22"))

    def test_base20(self):
        base20 = BaseConverter("0123456789abcdefghij")
        self.assertEqual("31e", base20.encode(1234))
        self.assertEqual(1234, base20.decode("31e"))
        self.assertEqual("-31e", base20.encode(-1234))
        self.assertEqual(-1234, base20.decode("-31e"))

    def test_exception(self):
        with self.assertRaises(ValueError):
            BaseConverter("abc", sign="a")
        self.assertIsInstance(BaseConverter("abc", sign="d"), BaseConverter)

    def test_repr(self):
        base7 = BaseConverter("cjdhel3", sign="g")
        self.assertEqual("<BaseConverter: base7 (cjdhel3)>", repr(base7))
