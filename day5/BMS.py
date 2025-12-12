account = {}
current_id = 1001

def create_account(name, balance=0):
    global current_id
    account[current_id] = {"id": current_id, "name": name, "balance": balance}
    current_id += 1
    return f"{name} your ID for Future Operations: {current_id-1}"

def deposit(id, amount):
    if id in account:
        account[id]["balance"] += amount
        print(f"deposit of {amount} to {id} account successfulL")

def withdraw(id, amount):
    if id in account:
        if account[id]["balance"] >= amount:
            account[id]["balance"] -= amount
            print(f"withdraw of {amount} from {id} account successfulL")
        else:
            print("Insufficient funds")

def check_balance(id):
    if id in account:
        return account[id]["balance"]

def transfer_money(amount, from_id, to_id):
    if (from_id and to_id) in account:
        if account[from_id]["balance"] >= amount:
            account[from_id]["balance"] -= amount
            account[to_id]["balance"] += amount
            print(f"Transfer of {amount} from {from_id} to {to_id} account successfulL")


print(create_account("sanket", 1000))
print(create_account("Abhi", 1000))
deposit(1001, 1000)
print("CURRENT bALANCE: ",check_balance(1001))
withdraw(1001, 500)
print("CURRENT bALANCE: ",check_balance(1001))
transfer_money(250,1001,1002)
print("CURRENT bALANCE: ",check_balance(1001))
print("CURRENT bALANCE: ",check_balance(1002))

