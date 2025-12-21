from zoodb import *
from debug import *

import os
import hashlib
import random
import pbkdf2


def gentoken(password):
    hashinput = "%s%.10f" % (password, random.random())
    return hashlib.md5(hashinput.encode("utf-8")).hexdigest()

def authenticate(username, password):
    creddb = cred_setup()
    cred = creddb.query(Cred).get(username)
    password_hashed = pbkdf2.PBKDF2(password, cred.salt).hexread(32)
    if cred.password_hashed == password_hashed:
        cred.token = gentoken(password)
        creddb.commit()
        return cred.token
    else:
        return None

def register_cred(username, password):
    creddb = cred_setup()
    newcred = Cred()
    newcred.username = username
    newcred.salt = os.urandom(8)
    newcred.password_hashed = pbkdf2.PBKDF2(password, newcred.salt).hexread(32)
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

def get_token(username):
    creddb = cred_setup()
    cred = creddb.query(Cred).get(username)
    if not Cred:
        return None

    return cred.token
