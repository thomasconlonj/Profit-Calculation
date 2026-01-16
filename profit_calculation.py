#Thomas Conlon
#Section 1
#On my honor, I have neither received nor given any unauthorized assistance on this assignment

Customers = float(input("How many customers shopped in your store today? " ))
print("")

# PENS
print("This store has a sale on pens.")
BoxesOfPens = float(input("How many boxes of pens did the store receive? "))
PensPerBox = float(input("How many pens are in each box? "))
StoreCost_Pens = float(input("How much did the store pay for the entire order? "))
CustomerCost_Pens = float(input("How much does the customer pay for ONE box of pens? "))
PenCustomers = float(input("How many customers bought pens? "))
QuantitySold_Pens = float(input("How many boxes of pens were sold today? "))

print("")

# BOOKS
print("This store has a sale on books.")
BagsOfBooks = float(input("How many bags of books did the store receive? "))
BooksPerBag = float(input("How many books are in each bag? "))
StoreCost_Books = float(input("How much did the store pay for the entire order? "))
CustomerCost_Books = float(input("How much does the customer pay for ONE bag of books? "))
BookCustomers = float(input("How many customers bought books? "))
QuantitySold_Books = float(input("How many bags of books were sold today? "))

print("")

# PENCILS
print("This store has a sale on pencils.")
PackagesOfPencils = float(input("How many packages of pencils did the store receive? "))
PencilsPerPackage = float(input("How many pencils are in each package? "))
StoreCost_Pencils = float(input("How much did the store pay for the entire order? "))
CustomerCost_Pencils = float(input("How much does the customer pay for ONE package of pencils? "))
PencilCustomers = float(input("How many customers bought pencils? "))
QuantitySold_Pencils = float(input("How many packages of pencils were sold today? "))


print("")
print("")

#PRINT STATEMENTS

#PENS
PercentOfPenCustomers = (PenCustomers / Customers) * 100
print(PercentOfPenCustomers, "% of the customers bought pens.")

AveBoxesBought_Pens = QuantitySold_Pens / PenCustomers
print("The average number of boxes of pens bought by a customer was:", round(AveBoxesBought_Pens,2))

TotalCustomerAmount_Pens = QuantitySold_Pens * CustomerCost_Pens
print("Customers paid a total of $", round(TotalCustomerAmount_Pens, 2), "for pens.")

Profit_Pens = TotalCustomerAmount_Pens - StoreCost_Pens * (QuantitySold_Pens / BoxesOfPens)
print("Store profit is: $", round(Profit_Pens, 2))

#BOOKS
PercentOfBookCustomers = (BookCustomers / Customers) * 100
print(PercentOfBookCustomers, "% of the customers bought books.")

AveBagsBought_Books = QuantitySold_Books / BookCustomers
print("The average number of bags of books bought by a customer was:", round(AveBagsBought_Books,2))

TotalCustomerAmount_Books = QuantitySold_Books * CustomerCost_Books
print("Customers paid a total of $", round(TotalCustomerAmount_Books, 2), "for books.")

Profit_Books = TotalCustomerAmount_Books - StoreCost_Books * (QuantitySold_Books / BagsOfBooks)
print("Store profit is: $", round(Profit_Books, 2))

#PENCILS
PercentOfPencilCustomers = (PencilCustomers / Customers) * 100
print(PercentOfPencilCustomers, "% of the customers bought pencils.")

AvePackagesBought_Pencils = QuantitySold_Pencils / PencilCustomers
print("The average number of packages of pencils bought by a customer was:", round(AvePackagesBought_Pencils,2))

TotalCustomerAmount_Pencils = QuantitySold_Pencils * CustomerCost_Pencils
print("Customers paid a total of $", round(TotalCustomerAmount_Pencils, 2), "for pencils.")

Profit_Pencils = TotalCustomerAmount_Pencils - StoreCost_Pencils * (QuantitySold_Pencils / PackagesOfPencils)
print("Store profit is: $", round(Profit_Pencils, 2))

#TOTAL PROFIT
TotalProfit = Profit_Pens + Profit_Books + Profit_Pencils
print("Total profit on the three items is: $",round(TotalProfit, 2))

#INCREASE PROFIT $$$
print("")
print("Time to increase your profit!")
PercentIncrease_Pens = float(input("What percentage do you want to increase the price of pens by? "))
PercentIncrease_Books = float(input("What percentage do you want to increase the price of books by? "))
PercentIncrease_Pencils = float(input("What percentage do you want to increase the price of pencils by? "))

NewProfit_Pens = Profit_Pens * (1 + PercentIncrease_Pens / 100)
NewProfit_Books = Profit_Books * (1 + PercentIncrease_Books / 100)
NewProfit_Pencils = Profit_Pencils * (1 + PercentIncrease_Pencils / 100)
print("If the prices were increased, the stores profit would be: $", round(NewProfit_Pens + NewProfit_Books + NewProfit_Pencils, 2))