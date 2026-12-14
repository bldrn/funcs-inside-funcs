def commission_decorator(func):
    def wrapper(balance, amount):
        commission = 1  # საკომისიო: 1 ლარი
        total_amount = amount + commission  # გადასახდელი თანხა + საკომისიო

        # ვამოწმებთ, არის თუ არა ანგარიშზე საკმარისი თანხა
        if balance < total_amount:
            return f"შეცდომა: ანგარიშზე არასაკმარისი თანხაა! საჭიროა {total_amount} ლარი (1 ლარი საკომისიოს ჩათვლით), ბალანსზეა {balance} ლარი."

        # საკომისიოს ჩამოჭრა ბალანსიდან ფუნქციის გამოძახებამდე
        balance_after_commission = balance - commission
        return func(balance_after_commission, amount)

    return wrapper


@commission_decorator
def make_transaction(balance, amount):
    remaining_balance = balance - amount
    return f"ტრანზაქცია წარმატებით შესრულდა! გადახდილია: {amount} ლარი (საკომისიო: 1 ლარი). დარჩენილი ბალანსი: {remaining_balance} ლარი."


# --- მაგალითები ---

# 1. წარმატებული ტრანზაქცია (ბალანსი: 50, გადასახდელი: 20 + 1 საკომისიო)
print(make_transaction(50, 20))

# 2. არასაკმარისი თანხა (ბალანსი: 20, გადასახდელი: 20 + 1 საკომისიო = 21)
print(make_transaction(20, 20))
