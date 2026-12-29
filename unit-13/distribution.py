#Floor Distribution and Modulo

#Stimulating the distribution of exercise books

total_books = 50
number_of_groups = 6

#Leftovers
books_per_group = total_books // number_of_groups
leftover_books = total_books % number_of_groups

#To check if it's even or odd
if total_books % 2 == 0:
    number_type = "Even"
else:
    number_type = "Odd"

    #Print results
    print("Product :, Exercise Books")
    print("Total Books:", total_books)
    print("Number Of Groups:", number_of_groups)
    print("Books Per Group:", books_per_groups)
    print("Leftover Books:", leftover_books)
    print("Total Number Type:", number_type)
