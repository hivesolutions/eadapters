#!/usr/bin/python
# -*- coding: utf-8 -*-

import appier

from . import base


class EInstagramPost(base.EBase):

    shortcode = appier.field()

    media_type = appier.field()

    permalink = appier.field()

    caption = appier.field()

    alt_text = appier.field()

    timestamp = appier.field(type=int)

    image_url = appier.field()

    image_large_url = appier.field()

    image_thumbnail_url = appier.field()

    video_url = appier.field()
