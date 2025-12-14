#!/usr/bin/env python3
import rpclib
import sys
import bank
from debug import *


class BankRpcServer(rpclib.RpcServer):
    def rpc_add_account(self, username):
        return bank.add_account(username)
    def rpc_get_balance(self, username):
        return bank.balance(username)
    def rpc_increase_balance(self, username, amount):
        return bank.increase_balance(username, amount)
    def rpc_decrease_balance(self, username, amount):
        return bank.decrease_balance(username, amount)
    def rpc_add_transfer(self, sender, recipient, zoobars):
        return bank.add_transfer(sender, recipient, zoobars)
    def rpc_get_transfer_log(self, username):
        return bank.get_log(username)


if len(sys.argv) != 2:
    print(sys.argv[0], "too few args")

s = BankRpcServer()
s.run_fork(sys.argv[1])
