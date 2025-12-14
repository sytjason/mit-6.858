import rpclib
import readconf
from zoodb import *
from debug import *

import time


def add_account(username):
    host = readconf.read_conf().lookup_host("bank")
    with rpclib.client_connect(host) as c:
        c.call("add_account", username=username)

def transfer(sender, recipient, zoobars):
    host = readconf.read_conf().lookup_host("bank")

    with rpclib.client_connect(host) as c:
        sender_balance = c.call("get_balance", username=sender)
        recipient_balance = c.call("get_balance", username=recipient)

        if sender_balance < 0 or recipient_balance < 0:
            raise ValueError()

        c.call("decrease_balance", username=sender, amount=zoobars)
        c.call("increase_balance", username=recipient, amount=zoobars)
        c.call("add_transfer", sender=sender, recipient=recipient, zoobars=zoobars)


def balance(username):
    host = readconf.read_conf().lookup_host("bank")
    with rpclib.client_connect(host) as c:
        zoobars = c.call("get_balance", username=username)
    return zoobars


def get_log(username):
    host = readconf.read_conf().lookup_host("bank")
    with rpclib.client_connect(host) as c:
        r = c.call("get_transfer_log", username=username)
    return r
