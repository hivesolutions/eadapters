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

    def test_list_instagram_posts(self):
        calls = []

        adapter = eadapters.Factory.get_adapter(name="budy")
        adapter.api = appier.MockObject(
            list_instagram_posts=lambda *args, **kwargs: calls.append(kwargs)
            or [
                dict(
                    shortcode="DQx1",
                    media_type="VIDEO",
                    permalink="https://www.instagram.com/reel/DQx1/",
                    caption="Filigrana com alma portuguesa",
                    alt_text="Brincos em filigrana",
                    timestamp=1764000000,
                    image_url="https://budy.example.com/api/media/1/data",
                    image_large_url="https://budy.example.com/api/media/2/data",
                    image_thumbnail_url="https://budy.example.com/api/media/3/data",
                    video_url="https://budy.example.com/api/media/4/data",
                ),
                dict(shortcode="DQx2", media_type="CAROUSEL_ALBUM"),
            ]
        )

        instagram_posts = adapter.list_instagram_posts(limit=100)

        self.assertEqual(calls, [dict(limit=100)])
        self.assertEqual(len(instagram_posts), 2)
        self.assertEqual(
            isinstance(instagram_posts[0], eadapters.models.BDInstagramPost), True
        )
        self.assertEqual(
            isinstance(instagram_posts[0], eadapters.models.EInstagramPost), True
        )
        self.assertEqual(instagram_posts[0].shortcode, "DQx1")
        self.assertEqual(instagram_posts[0].media_type, "VIDEO")
        self.assertEqual(
            instagram_posts[0].permalink, "https://www.instagram.com/reel/DQx1/"
        )
        self.assertEqual(instagram_posts[0].caption, "Filigrana com alma portuguesa")
        self.assertEqual(instagram_posts[0].alt_text, "Brincos em filigrana")
        self.assertEqual(instagram_posts[0].timestamp, 1764000000)
        self.assertEqual(
            instagram_posts[0].image_url, "https://budy.example.com/api/media/1/data"
        )
        self.assertEqual(
            instagram_posts[0].image_large_url,
            "https://budy.example.com/api/media/2/data",
        )
        self.assertEqual(
            instagram_posts[0].image_thumbnail_url,
            "https://budy.example.com/api/media/3/data",
        )
        self.assertEqual(
            instagram_posts[0].video_url, "https://budy.example.com/api/media/4/data"
        )
        self.assertEqual(instagram_posts[1].shortcode, "DQx2")
        self.assertEqual(instagram_posts[1].media_type, "CAROUSEL_ALBUM")
        self.assertEqual(instagram_posts[1].image_url, None)
        self.assertEqual(instagram_posts[1].video_url, None)

        instagram_posts = adapter.list_instagram_posts(
            limit=10, sort=[("timestamp", "descending")]
        )

        self.assertEqual(
            calls, [dict(limit=100), dict(limit=10, sort="timestamp:descending")]
        )
        self.assertEqual(len(instagram_posts), 2)

        adapter.api = appier.MockObject(list_instagram_posts=lambda *args, **kwargs: [])

        self.assertEqual(adapter.list_instagram_posts(), [])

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
