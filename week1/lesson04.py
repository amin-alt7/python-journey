first_name = "Alan"
last_name = "Turing"
birth_year = 1912

username = first_name[0] + last_name + str(birth_year % 100)

print("Username:", username)
print("Username length:", len(username))