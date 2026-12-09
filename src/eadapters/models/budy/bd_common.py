#!/usr/bin/python
# -*- coding: utf-8 -*-

import json

import appier


class BDCommon(object):

    @classmethod
    def get_l(cls, *args, **kwargs):
        return cls(*args, **kwargs)

    @classmethod
    def bd_id_e(cls, value, default=None):
        return cls._bd_type_e(value, int, default=default)

    @classmethod
    def bd_unicode_e(cls, value, default=None):
        return cls._bd_type_e(value, appier.legacy.UNICODE, default=default)

    @classmethod
    def bd_json_e(cls, value, sort_keys=False, default=None):
        if value == None:
            return default
        return json.dumps(value, sort_keys=sort_keys)

    @classmethod
    def bd_unicode_d(cls, model, attribute, default=None):
        return cls._bd_type_d(model, attribute, appier.legacy.UNICODE, default=default)

    @classmethod
    def bd_json_d(cls, model, attribute, default=None):
        value = cls.bd_value_d(model, attribute)
        if value == None:
            return default
        return json.loads(value)

    @classmethod
    def bd_value_d(cls, model, attribute, default=None):
        attributes = attribute.split(".")
        _model = model
        for attribute in attributes:
            _model = _model.get(attribute, None)
            if _model == None:
                break
        value = _model
        if value == None:
            value = default
        return value

    @classmethod
    def _bd_type_e(cls, value, type, default=None):
        if value == None:
            return default
        value = type(value)
        return value

    @classmethod
    def _bd_type_d(cls, model, attribute, type, default=None):
        value = cls.bd_value_d(model, attribute)
        if value == None:
            return default
        value = type(value)
        return value


def handle_not_found(function):
    def decorator(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except appier.HTTPError as error:
            _handle_not_found(error)
            raise error

    return decorator


def handle_error(function, fallback=None, code=400, encoding="utf-8"):
    def decorator(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except appier.HTTPError as error:
            _handle_error(error, fallback=fallback, code=code, encoding=encoding)

    return decorator


def _handle_not_found(error):
    # only the error of budy itself saying that the entity does
    # not exist is converted, any other error (eg: a proxy that
    # is not able to reach budy) is kept as it's a real failure
    if not error.code == 404:
        return

    # reads the body of the error as JSON, notice that a body that
    # is not valid UTF-8 (eg: the page of a proxy) is not from budy
    try:
        data_j = error.read_json()
    except UnicodeDecodeError:
        return
    if not isinstance(data_j, dict):
        return
    if not data_j.get("name", None) == "NotFoundError":
        return

    # raises the not found error with the message sent by budy, as
    # the entity not existing is an error of the request (client)
    message = data_j.get("message", None) or "Not found"
    raise appier.NotFoundError(message=message)


def _handle_error(error, fallback=None, code=400, encoding="utf-8"):
    # reads the complete set of data from the error (assumes
    # that the error is string based and implements a read interface)
    data = error.read()

    # tries to retrieve the proper message by decoding the
    # received bytes using the provided encoding value, in
    # case it fails sets a default message (as fallback)
    is_bytes = appier.legacy.is_bytes(data)
    try:
        data_s = data.decode(encoding) if is_bytes else str(data)
    except UnicodeDecodeError:
        data_s = "Undefined message"

    try:
        # tries to load the data as a JSON based message (for
        # structure parsing) may fail due to bad JSON structure
        # if the message data is not JSON valid
        data_j = json.loads(data_s)

        # tries to retrieve the message from the provided
        # information, as expected by the structure
        message = data_j.get("message", None)
    except Exception:
        # in case there was an unexpected error interpreting
        # the data then sets the data itself as the message
        message = data_s

    # in case the message is defined special final characters
    # must be removed in order to normalize the message
    if message:
        message = message.rstrip(".")

    # in case there is no message then uses the fallback instead
    # as the fallback should represent the same error but in a
    # much broader sense (less accurate)
    fallback = fallback or data_s
    message = message or fallback

    # raises the error as an exception using the proper internal
    # usage error format (as expected by upper layers)
    raise appier.OperationalError(message=message, code=code)
