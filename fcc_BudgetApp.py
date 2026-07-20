# Build a Budget App
# In this lab, you will build a simple budget app that tracks spending in different categories and can show the relative spending percentage on a graph.

# Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

# User Stories:

# You should have a Category class that accepts a name as the argument.

# The Category class should have an instance attribute ledger that is a list, and contains the list of transactions.

# The Category class should have the following methods:

# A deposit method that accepts an amount and an optional description. If no description is given, it should default to an empty string. The method should append an object to the ledger list in the form of {'amount': amount, 'description': description}.
# A withdraw method that accepts an amount and an optional description (default to an empty string). The method should store in ledger the amount passed in as a negative number, and should return True if the withdrawal succeeded and False otherwise.
# A get_balance method that returns the current category balance based on ledger.
# A transfer method that accepts an amount and another Category instance, withdraws the amount with description Transfer to [Destination], deposits it into the other category with description Transfer from [Source], where [Destination] and [Source] should be replaced by the name of destination and source categories. The method should return True when the transfer is successful, and False otherwise.
# A check_funds method that accepts an amount and returns False if it exceeds the balance or True otherwise. This method must be used by both the withdraw and transfer methods.
# When a Category object is printed, it should:

# Display a title line of 30 characters with the category name centered between * characters.
# List each ledger entry with up to 23 characters of its description left-aligned and the amount right-aligned (two decimal places, max 7 characters).
# Show a final line Total: [balance], where [balance] should be replaced by the category total.
# Here is an example usage:

# food = Category('Food')
# food.deposit(1000, 'initial deposit')
# food.withdraw(10.15, 'groceries')
# food.withdraw(15.89, 'restaurant and more food for dessert')
# clothing = Category('Clothing')
# food.transfer(50, clothing)
# print(food)
# And here is an example of the output:

# *************Food*************
# initial deposit        1000.00
# groceries               -10.15
# restaurant and more foo -15.89
# Transfer to Clothing    -50.00
# Total: 923.96
# You should have a function outside the Category class named create_spend_chart(categories) that takes a list of categories and returns a bar-chart string. To build the chart:

# Start with the title Percentage spent by category.
# Calculate percentages from withdrawals only and not from deposits. The percentage should be the percentage of the amount spent for each category to the total spent for all categories (rounded down to the nearest 10).
# Label the y-axis from 100 down to 0 in steps of 10.
# Use o characters for the bars.
# Include a horizontal line two spaces past the last bar.
# Write category names vertically below the bar.
# This function will be tested with up to four categories.

# Make sure to match the spacing of the example output exactly:

# Percentage spent by category
# 100|          
#  90|          
#  80|          
#  70|          
#  60| o        
#  50| o        
#  40| o        
#  30| o        
#  20| o  o     
#  10| o  o  o  
#   0| o  o  o  
#     ----------
#      F  C  A  
#      o  l  u  
#      o  o  t  
#      d  t  o  
#         h     
#         i     
#         n     
#         g     
# NOTE: open the browser console with F12 to see a more verbose output of the tests.

# Tests:
# Waiting:1. The deposit method should create a specific object in the ledger instance variable.
# Waiting:2. Calling the deposit method with no description should create a blank description.
# Waiting:3. The withdraw method should create a specific object in the ledger instance variable.
# Waiting:4. Calling the withdraw method with no description should create a blank description.
# Waiting:5. The withdraw method should return True if the withdrawal took place.
# Waiting:6. Calling food.deposit(900, 'deposit') and food.withdraw(45.67, 'milk, cereal, eggs, bacon, bread') should return a balance of 854.33.
# Waiting:7. Calling the transfer method on a category object should create a specific ledger item in that category object.
# Waiting:8. The transfer method should return True if the transfer took place.
# Waiting:9. Calling transfer on a category object should reduce the balance in the category object.
# Waiting:10. The transfer method should increase the balance of the category object passed as its argument.
# Waiting:11. The transfer method should create a specific ledger item in the category object passed as its argument.
# Waiting:12. The check_funds method should return False if the amount passed to the method is greater than the category balance.
# Waiting:13. The check_funds method should return True if the amount passed to the method is not greater than the category balance.
# Waiting:14. The withdraw method should return False if the withdrawal didn't take place.
# Waiting:15. The transfer method should return False if the transfer didn't take place.
# Waiting:16. Printing a Category instance should give a different string representation of the object.
# Waiting:17. Title at the top of create_spend_chart chart should say Percentage spent by category.
# Waiting:18. create_spend_chart chart should have correct percentages down the left side.
# Waiting:19. The height of each bar on the create_spend_chart chart should be rounded down to the nearest 10.
# Waiting:20. Each line in create_spend_chart chart should have the same length. Bars for different categories should be separated by two spaces, with additional two spaces after the final bar.
# Waiting:21. create_spend_chart should correctly show horizontal line below the bars. Using three - characters for each category, and in total going two characters past the final bar.
# Waiting:22. create_spend_chart chart should not have new line character at the end.
# Waiting:23. create_spend_chart chart should have each category name written vertically below the bar. Each line should have the same length, each category should be separated by two spaces, with additional two spaces after the final category.
# Waiting:24. create_spend_chart should print a different chart representation. Check that all spacing is exact. Open your browser console with F12 for more details.




# class Category:
#     def __init__(self,name):
#         self.name=name
#         self.ledger=[]
#     def deposit(self,amount,description=""):
#         self.ledger.append






# class Category:
#     def __init__(self, name):
#         self.name = name
#         self.ledger = []

#     def deposit(self, amount, description=""):
#         self.ledger.append({
#             "amount": amount,
#             "description": description
#         })

#     def withdraw(self, amount, description=""):
#         if self.check_funds(amount):
#             self.ledger.append({
#                 "amount": -amount,
#                 "description": description
#             })
#             return True
#         return False

#     def get_balance(self):
#         return sum(item["amount"] for item in self.ledger)

#     def transfer(self, amount, category):
#         if self.check_funds(amount):
#             self.withdraw(amount, f"Transfer to {category.name}")
#             category.deposit(amount, f"Transfer from {self.name}")
#             return True
#         return False

#     def check_funds(self, amount):
#         return amount <= self.get_balance()

#     def __str__(self):
#         title = self.name.center(30, "*") + "\n"
#         items = ""
#         for entry in self.ledger:
#             desc = entry["description"][:23]
#             amt = f"{entry['amount']:.2f}"[:7]
#             items += f"{desc:<23}{amt:>7}\n"
#         total = f"Total: {self.get_balance():.2f}"
#         return title + items + total


# def create_spend_chart(categories):
#     withdrawals = []

#     for category in categories:
#         total = 0
#         for item in category.ledger:
#             if item["amount"] < 0:
#                 total += -item["amount"]
#         withdrawals.append(total)

#     total_spent = sum(withdrawals)

#     percentages = []
#     for amount in withdrawals:
#         percent = int((amount / total_spent) * 100) if total_spent else 0
#         percentages.append((percent // 10) * 10)

#     chart = "Percentage spent by category\n"

#     for i in range(100, -1, -10):
#         chart += f"{i:>3}|"
#         for p in percentages:
#             if p >= i:
#                 chart += " o "
#             else:
#                 chart += "   "
#         chart += " \n"

#     chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

#     max_len = max(len(category.name) for category in categories)

#     for i in range(max_len):
#         chart += "     "
#         for category in categories:
#             if i < len(category.name):
#                 chart += category.name[i] + "  "
#             else:
#                 chart += "   "
#         if i != max_len - 1:
#             chart += "\n"

#     return chart




class Category:
    def __init__(self,name):
        self.name=name
        self.ledger=[]
    
    def deposit(self,amount,description=""):
        transaction={
            "amount": amount,
            "description": description
            }
        self.ledger.append(transaction)

    def withdraw(self,amount,description=""):
        if self.check_funds(amount):
            transaction= {
                "amount": -amount,
                "description": description
            }
            self.ledger.append(transaction)
            return True
        else:
            return False

    def get_balance(self):
        balance=0
        for item in self.ledger:
            balance=balance+item["amount"]
        return balance

    

    def transfer(self,amount,category):
        if self.check_funds(amount):
            self.withdraw(amount, "Transfer to "  + category.name)
            category.deposit(amount,"Transfer from "+self.name)
            return True
        else:
            return False

    def check_funds(self,amount):
        if amount>self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        result=""
        title=self.name.center(30,"*")+"\n"
        result=result+title
        
        for item in self.ledger:
            description=item["description"]
            if len(description)>23:
                description=description[:23]
            
            amount=f"{item['amount']:.2f}"
            
            if len(amount)>7:
                amount=amount[:7]
            result=result+description.ljust(23)
            result= result+amount.rjust(7)
            result=result+"\n"

        result=result+f"Total: {self.get_balance():.2f}"
        return result

        

def create_spend_chart(categories):
    spending=[]
    for category in categories:
        total=0
        for item in category.ledger:
            if item["amount"]<0:
                total=total+abs(item["amount"])
        spending.append(total)

    total_spent=0
    
    for amount in spending:
        total_spent=total_spent+amount
    
    percentages=[]
    
    for amount in spending:
        if total_spent==0:
            percent=0
        else:
            percent=int((amount/total_spent)*100)
        percent=(percent//10)*10
        percentages.append(percent)

    chart="Percentage spent by category\n"


    for number in range(100,-1,-10):
        chart=chart + str(number).rjust(3)+"|"
        for percent in percentages:
            if percent>=number:
                chart=chart+" o "
            else:
                chart = chart + "   "

        chart=chart+" \n"

    chart=chart + "    "

    for i in range(len(categories)*3+1):
        chart=chart+"-"

    chart=chart+"\n"
    longest_name=0
    for category in categories:
        if len(category.name)>longest_name:
            longest_name=len(category.name)


    for i in range(longest_name):
        chart = chart + "     "
        for category in categories:
            if i < len(category.name):
                chart=chart+category.name[i] + "  "
            else:
                chart=chart + "   "

        if i!=longest_name-1:
            chart=chart+"\n"

    return chart





food = Category("Food")
food.deposit(900, "deposit")
food.withdraw(105.55,"tax")

clothing = Category("Clothing")
clothing.deposit(500, "deposit")
clothing.withdraw(33.40,"tax")

auto = Category("Auto")
auto.deposit(1000, "deposit")
auto.withdraw(10.99,"tax")


print(food)
print(clothing)
print(auto)

print(create_spend_chart([food, clothing, auto]))