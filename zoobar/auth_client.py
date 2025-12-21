from debug import *
from zoodb import *
import rpclib

sys.path.append(os.getcwd())
import readconf

def login(username, password):
    persondb = person_setup()
    person = persondb.query(Person).get(username)
    if not person:
        return None

    host = readconf.read_conf().lookup_host("auth")
    with rpclib.client_connect(host) as c:
        return c.call("authenticate", username=username, password=password)

def register(username, password):
    persondb = person_setup()
    person = persondb.query(Person).get(username)
    if person:
        return None
    newperson = Person()
    newperson.username = username

    host = readconf.read_conf().lookup_host("auth")
    with rpclib.client_connect(host) as c:
        newtoken = c.call("register_cred", username=username, password=password)

    persondb.add(newperson)
    persondb.commit()
    return newtoken

def check_token(username, token):
    host = readconf.read_conf().lookup_host("auth")
    with rpclib.client_connect(host) as c:
        return c.call("check_token", username=username, token=token)

def get_token(username):
    host = readconf.read_conf().lookup_host("auth")
    with rpclib.client_connect(host) as c:
        return c.call("get_token", username=username)
