# Mini Registration Form

print("\n======= STUDENT REGISTRATION FORM =======")
# Collect details from the user

name = input("Enter your full name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
gpa = input("Enter your gpa: ")


#Cleaning text with strip
name = name.strip().title()
country= country.strip().title()
age = age.strip()
gpa = gpa.strip()

print("\n=======REGISTRATION SUMMARY ==========")
print(f"Full Name: {name}")
print(f"Country : {country}")
print(f"Age     : {age}")
print(f"GPA     : {gpa}")
print("\nThank you for registering!")

