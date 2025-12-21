import rpclib
from zoodb import *
from debug import *

import time

def add_account(username, token):
    bankdb = bank_setup()
    newaccount = Bank()
    newaccount.username = username
    newaccount.zoobars = 10
    newaccount.token = token
    bankdb.add(newaccount)
    bankdb.commit()

def balance(username):
    bankdb = bank_setup()
    bank = bankdb.query(Bank).get(username)
    if not bank:
        return 0
    return bank.zoobars

def transfer(sender, token, recipient, zoobars):
    bankdb = bank_setup()
    sender_bank = bankdb.query(Bank).get(sender)
    if token != sender_bank.token:
        print(f"invalid token, can't transfer from {sender} to {recipient} {zoobars} zoobars")
        print(f"{token} != {sender_bank.token}")
        return None
    recipient_bank = bankdb.query(Bank).get(recipient)
    sender_bank.zoobars -= zoobars
    recipient_bank.zoobars += zoobars
    bankdb.commit()

    transfer = Transfer()
    transfer.sender = sender
    transfer.recipient = recipient
    transfer.amount = zoobars
    transfer.time = time.asctime()
    transferdb = transfer_setup()
    transferdb.add(transfer)
    transferdb.commit()

def update_token(username, token):
    bankdb = bank_setup()
    bank = bankdb.query(Bank).get(username)
    if not username:
        print(f"Unable to find {username} in db, update token failed")
        return None
    bank.token = token
    bankdb.commit()

def get_log(username):
    db = transfer_setup()
    l = db.query(Transfer).filter(
        or_(Transfer.sender == username, Transfer.recipient == username)
    )
    r = []
    for t in l:
        r.append(
            {
                "time": t.time,
                "sender": t.sender,
                "recipient": t.recipient,
                "amount": t.amount,
            }
        )
    return r
