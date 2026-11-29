#!/usr/bin/python
# -*- coding: utf-8 -*-

from . import bd_common

from .. import instagram_post


class BDInstagramPost(instagram_post.EInstagramPost, bd_common.BDCommon):
    pass
