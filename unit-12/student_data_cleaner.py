#Messy Student Registration Data

raw_name= "  odionye vivian chibuzor    "
raw_email = "     ODIONYEVIVIANCHIBUZOR@GMAIL.COM    "
raw_phone = "  080-615-295-77  "

#Clean the registration data using method chaining

name =raw_name.strip() . title()
email =raw_email.strip().lower()
phone =raw_phone.strip() . replace("-","")

email_valid = "@" in email
phone_valid = len(phone) == 11

print("STUDENT PROFILE")
print("***************")
print("Name:", name)
print("Email:", email)
print("Telephone:", phone)
print("Email Valid:", email_valid)
print("Phone Valid:", phone_valid)
print("****************")
