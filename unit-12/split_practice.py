#Splittibg and reassembling text

countries = "Nigeria, Ghana, South Africa, Rwanda, Senegal, Kenya, Uganda"

date = "26/12/2026"

country_list = countries.split(",")
print(country_list)

date_parts = date.split("/")
print(date_parts)

print("Day:", date_parts[0])
print("Month:", date_parts[1])
print("Year:", date_parts[2])
