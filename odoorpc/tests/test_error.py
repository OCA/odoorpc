import unittest

from odoorpc.error import RPCError


class TestError(unittest.TestCase):
    def test_rpcerror_unicode_message(self):
        message = "é"
        exc = RPCError(message)
        str(exc)

    def test_rpcerror_str_message(self):
        message = "é"
        exc = RPCError(message)
        str(exc)
