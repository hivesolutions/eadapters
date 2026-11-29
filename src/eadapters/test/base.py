#!/usr/bin/python
# -*- coding: utf-8 -*-

import unittest

import appier

import eadapters


class BaseTest(unittest.TestCase):

    def test_basic(self):
        self.assertEqual(1 + 1, 2)

    def test_list_instagram_posts(self):
        adapter = eadapters.BaseAdapter()

        self.assertRaises(
            appier.NotImplementedError,
            lambda: adapter.list_instagram_posts(limit=100),
        )

    def test_set_gift_slip_order(self):
        adapter = eadapters.BaseAdapter()

        self.assertRaises(
            appier.NotImplementedError,
            lambda: adapter.set_gift_slip_order(True, "key"),
        )

    def test_set_notes_order(self):
        adapter = eadapters.BaseAdapter()

        self.assertRaises(
            appier.NotImplementedError,
            lambda: adapter.set_notes_order("Wrap separately", "key"),
        )
