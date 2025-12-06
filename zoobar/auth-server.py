#!/usr/bin/env python3

import rpclib
import sys
import auth
from debug import *


class AuthRpcServer(rpclib.RpcServer):
    def rpc_register_cred(self, username, password):
        return auth.register_cred(username, password)
    def rpc_authenticate(self, username, password):
        return auth.authenticate(username, password)
    def rpc_check_token(self, username, token):
        return auth.check_token(username, token)


if len(sys.argv) != 2:
    print(sys.argv[0], "too few args")

s = AuthRpcServer()
s.run_fork(sys.argv[1])
