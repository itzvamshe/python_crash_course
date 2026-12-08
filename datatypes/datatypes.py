# strings '' or ""
# methods : title(), upper(), lower()
#
# f-string : f" hello , { name }."
# escape characters \t - tab \n - new line
#
# strip unwanted spaces using methods : right side rstrip()
#                                       left side lstrip() 
#                                       strip() overall
#
# arithematic operations : + , - ,*, /,**

# variables which are captailized are constants
# PI  = 3.14





# reassigning a variable
message = "hello python world"
print(message)

message = "hello python crash course world"
print(message)

# string formating and case methods

first_name = "ada"
last_name  = "lovelace"
full_name = f"{first_name} {last_name}";
print(f"hello, {full_name.title()}"); # title() -> captilizes the first letter of the word.


# whitespace , strpping and prefix removal

text = " python "
print(text.strip()) # 'python'

url = "https://nostarch.com"
print(url.removeprefix("https://"))  # 'nostarch.com'

#numbers , underscores , multiple assigmnent

universe_age = 14_000_000_000

x , y , z = 0,0,0

print (3 ** 2 ) # 9
print( 4 / 2 ) # 2.0

# division returns float values not integers


