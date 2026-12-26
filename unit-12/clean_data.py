#Cleaning messing data

name = "        odiONye ViVian CHIBUzor       "
career = "       CUStoMer serViCe repreSenTaTive        "

#print original value
print("Original Name:", repr(name))
print("Original Career:" , repr(career))

#Clean the strings)
clean_name = name.strip() .title()
clean_career = career.strip() .lower()

#Use Replace
Clean_Career = clean_career.replace("representative", "rep")

                            
#Print Cleaned Value
print("Cleaned Name:", clean_name)
print("Cleaned Career:", clean_career)
print(Clean_Career)

print("Cleaned Career:", Clean_Career)
