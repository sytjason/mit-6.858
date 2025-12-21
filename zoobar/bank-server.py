#!/usr/bin/env python3
import rpclib
import sys
import bank
from debug import *


class BankRpcServer(rpclib.RpcServer):
    def rpc_add_account(self, username, token):
        return bank.add_account(username, token)
    def rpc_get_balance(self, username):
        return bank.balance(username)
    def rpc_transfer(self, sender, token, recipient, amount):
        return bank.transfer(sender, token, recipient, amount)
    def rpc_get_transfer_log(self, username):
        return bank.get_log(username)
    def rpc_update_token(self, username, token):
        return bank.update_token(username, token)



if len(sys.argv) != 2:
    print(sys.argv[0], "too few args")

s = BankRpcServer()
s.run_fork(sys.argv[1])
