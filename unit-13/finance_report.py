import math
#Weekly Sales Report

business_name = "Veeventures Conglomerate"

sales = [ 125000, 98000, 143500, 110000]
total_sales = sum(sales)
average_sales = total_sales / len(sales)
highest_sales = max(sales)
lowest_sales = min(sales)
rounded_average = math.ceil(average_sales)


print("\n========FINANCIAL REPORT========")
print("Business Name:", business_name)
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Average Weekly Sales: $ {average_sales:,.2f}")
print(f"Highest Weekly Sales: $ {highest_sales:,.2f}")
print(f"Lowest Weekly Sales: ${lowest_sales:,.2f}")
print(f"Rounded Average Sales: ${rounded_average:,.2f}")
print("=====================")
