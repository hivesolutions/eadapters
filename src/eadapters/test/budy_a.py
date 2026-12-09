#!/usr/bin/python
# -*- coding: utf-8 -*-

import logging
import unittest

import appier

import eadapters


class BudyAdapterTest(unittest.TestCase):

    def setUp(self):
        self.app = appier.App(level=logging.ERROR)
        self.app._register_models_m(eadapters.models, name="eadapters")

    def tearDown(self):
        self.app.unload()

    def test_get_product(self):
        not_found = self._http_error(
            404,
            b'{"name": "NotFoundError", "message": "Product not found", "code": 404}',
        )
        gateway = self._http_error(404, b"<html><body>404 page not found</body></html>")
        encoded = self._http_error(404, b"<html><body>caf\xe9</body></html>")
        other = self._http_error(
            404, b'{"name": "OperationalError", "message": "Missing", "code": 404}'
        )
        failure = self._http_error(
            500, b'{"name": "OperationalError", "message": "Failure", "code": 500}'
        )
        product = dict(
            id=1,
            short_description="Ring",
            product_id="1001",
            sku="R1001",
            supplier_code=None,
        )
        results = [product, not_found, gateway, encoded, other, failure]

        def get_product(id):
            result = results.pop(0)
            if isinstance(result, Exception):
                raise result
            return result

        adapter = eadapters.Factory.get_adapter(name="budy")
        adapter.api = appier.MockObject(get_product=get_product)

        product = adapter.get_product(1)

        self.assertEqual(product.id, 1)
        self.assertEqual(product.name, "Ring")

        with self.assertRaises(appier.NotFoundError) as context:
            adapter.get_product(2)

        self.assertEqual(context.exception.code, 404)
        self.assertEqual(context.exception.message, "Product not found")

        with self.assertRaises(appier.HTTPError) as context:
            adapter.get_product(3)

        self.assertEqual(context.exception.code, 404)
        self.assertEqual(context.exception, gateway)

        with self.assertRaises(appier.HTTPError) as context:
            adapter.get_product(4)

        self.assertEqual(context.exception.code, 404)
        self.assertEqual(context.exception, encoded)

        with self.assertRaises(appier.HTTPError) as context:
            adapter.get_product(5)

        self.assertEqual(context.exception.code, 404)
        self.assertEqual(context.exception, other)

        with self.assertRaises(appier.HTTPError) as context:
            adapter.get_product(6)

        self.assertEqual(context.exception.code, 500)
        self.assertEqual(context.exception, failure)

    def test_not_found(self):
        names = (
            "get_store",
            "get_product",
            "get_section",
            "slug_section",
            "get_brand",
            "slug_brand",
            "get_season",
            "slug_season",
            "get_category",
            "slug_category",
            "get_collection",
            "slug_collection",
            "get_color",
            "slug_color",
        )

        def lookup(value):
            raise self._http_error(
                404, b'{"name": "NotFoundError", "message": "Not there", "code": 404}'
            )

        adapter = eadapters.Factory.get_adapter(name="budy")
        adapter.api = appier.MockObject(**dict((name, lookup) for name in names))

        for name in names:
            with self.assertRaises(appier.NotFoundError) as context:
                getattr(adapter, name)("value")

            self.assertEqual(context.exception.message, "Not there")

    def test_set_gift_slip_order(self):
        calls = []

        adapter = eadapters.Factory.get_adapter(name="budy")
        adapter.api = appier.MockObject(
            set_gift_slip_order=lambda key, payload: calls.append((key, payload))
        )

        adapter.set_gift_slip_order(True, "key")

        self.assertEqual(calls, [("key", dict(gift_slip=True))])

        adapter.set_gift_slip_order(False, "other")

        self.assertEqual(
            calls, [("key", dict(gift_slip=True)), ("other", dict(gift_slip=False))]
        )

    def test_set_notes_order(self):
        calls = []

        adapter = eadapters.Factory.get_adapter(name="budy")
        adapter.api = appier.MockObject(
            set_notes_order=lambda key, payload: calls.append((key, payload))
        )

        adapter.set_notes_order("Wrap separately", "key")

        self.assertEqual(calls, [("key", dict(notes="Wrap separately"))])

        adapter.set_notes_order("", "other")

        self.assertEqual(
            calls, [("key", dict(notes="Wrap separately")), ("other", dict(notes=""))]
        )

    def _http_error(self, code, data):
        error = appier.MockObject(read=lambda: data)
        return appier.HTTPError(error, code=code, extended=False)
