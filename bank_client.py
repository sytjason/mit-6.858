import rpclib
import readconf
from zoodb import *
from debug import *

import time


def add_account(username, token):
    host = readconf.read_conf().lookup_host("bank")
    with rpclib.client_connect(host) as c:
        c.call("add_account", username=username, token=token)

def transfer(sender, token, recipient, zoobars):
    host = readconf.read_conf().lookup_host("bank")

    with rpclib.client_connect(host) as c:
        sender_balance = c.call("get_balance", username=sender)
        recipient_balance = c.call("get_balance", username=recipient)

        if sender_balance < 0 or recipient_balance < 0:
            raise ValueError()
        c.call("transfer", sender=sender, token=token, recipient=recipient, amount=zoobars)

def update_token(username, token):
    host = readconf.read_conf().lookup_host("bank")
    with rpclib.client_connect(host) as c:
        c.call("update_token", username=username, token=token)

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
