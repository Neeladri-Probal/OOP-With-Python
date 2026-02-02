balance = 3000
def buy_item(price):
    global balance
    print(balance)
    balance = balance - price
    print(balance)
    
buy_item(500)