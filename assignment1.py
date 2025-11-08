# Write a Python program that can do the following: - You have $50 - You buy an item that is $15, that has a 3% tax - Using the print() Print how much money you have left, after purchasing the item.

totalmoney = 50          
item_purchased = 15      
taxonItem = 3          

taxamount = (item_purchased / 100) * taxonItem   
totalamount = item_purchased + taxamount         
print("Total money left after purchasing is ", totalmoney - totalamount)
