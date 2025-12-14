import rpclib
from zoodb import *
from debug import *

import time

def add_account(username):
    bankdb = bank_setup()
    newaccount = Bank()
    newaccount.username = username
    newaccount.zoobars = 10
    bankdb.add(newaccount)
    bankdb.commit()

def balance(username):
    bankdb = bank_setup()
    bank = bankdb.query(Bank).get(username)
    return bank.zoobars

def increase_balance(username, amount):
    bankdb = bank_setup()
    bank = bankdb.query(Bank).get(username)
    bank.zoobars += amount
    new_balance = bank.zoobars
    bankdb.commit()
    return new_balance

def decrease_balance(username, amount):
    bankdb = bank_setup()
    bank = bankdb.query(Bank).get(username)
    if (bank.zoobars < amount):
        raise ValueError()
    bank.zoobars -= amount
    new_balance = bank.zoobars
    bankdb.commit()
    return new_balance

def add_transfer(sender, recipient, zoobars):
    transfer = Transfer()
    transfer.sender = sender
    transfer.recipient = recipient
    transfer.amount = zoobars
    transfer.time = time.asctime()
    transferdb = transfer_setup()
    transferdb.add(transfer)
    transferdb.commit()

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
