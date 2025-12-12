from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
# account={}
# current_id=1001
# def create_account(name,balance=0):
#     global current_id
#     account[current_id]={"ID":current_id,"name":name,"balance":balance}
#     current_id+=1
#     return current_id -1
# #
# def deposit(id,amount):
#     if id in account and amount>0:
#             account[id]["balance"]+=amount
#             return True
#     return False
#
# def withdraw(id,amount):
#     if id  in account:
#         if account[id]["balance"]>amount:
#             account[id]["balance"]-=amount
#             return True
#     return False
#
# def check_balance(id):
#     if id in account:
#         return account[id]["balance"]
#
#     return None
#
#
# def transfer_money(from_id, to_id, amount):
#     if from_id in account and to_id in account and amount > 0 and account[from_id]["balance"] >= amount:
#         account[from_id]["balance"] -= amount
#         account[to_id]["balance"] += amount
#         return True
#     return False
#
# def create_and_check(request):
#     # This is an example of how you would use your functions within a view.
#     new_account_id = create_account("Abhi", 1000)
#     deposit(new_account_id, 500)
#     balance = check_balance(new_account_id)
#     return HttpResponse(f"Account for Abhi created with ID {new_account_id}. New balance is {balance}.")



def home(request):
    return HttpResponse("Hello bhai")

