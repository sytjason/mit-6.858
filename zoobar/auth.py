from zoodb import *
from debug import *

import hashlib
import random


def gentoken(password):
    hashinput = "%s%.10f" % (password, random.random())
    return hashlib.md5(hashinput.encode("utf-8")).hexdigest()

def authenticate(username, password):
    creddb = cred_setup()
    cred = creddb.query(Cred).get(username)
    if cred.password == password:
        cred.token = gentoken(password)
        creddb.commit()
        return cred.token
    else:
        return None

def register_cred(username, password):
    creddb = cred_setup()
    newcred = Cred()
    newcred.username = username
    newcred.password = password
    newcred.token = gentoken(password)
    creddb.add(newcred)
    creddb.commit()
    return newcred.token

def check_token(username, token):
    creddb = cred_setup()
    cred = creddb.query(Cred).get(username)
    if not cred:
        return None
    return token == cred.token

