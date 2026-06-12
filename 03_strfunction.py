name = "gagan"

print(len(name))
print(name.endswith("gan"))

print(name.startswith("gag"))
print(name.capitalize())


# some programs of use string

# 1. lower()
text = "HELLO WORLD"
print("lower():", text.lower())

# 2. upper()
text = "hello world"
print("upper():", text.upper())

# 3. title()
text = "hello world"
print("title():", text.title())

# 4. capitalize()
text = "python programming"
print("capitalize():", text.capitalize())

# 5. strip()
text = "   Hello Python   "
print("strip():", text.strip())

# 6. lstrip()
text = "   Hello Python"
print("lstrip():", text.lstrip())

# 7. rstrip()
text = "Hello Python   "
print("rstrip():", text.rstrip())

# 8. replace()
text = "I like Python"
print("replace():", text.replace("Python", "AI"))

# 9. split()
text = "Apple,Banana,Mango"
print("split():", text.split(","))

# 10. join()
fruits = ["Apple", "Banana", "Mango"]
print("join():", "-".join(fruits))

# 11. find()
text = "Python Programming"
print("find():", text.find("Program"))

# 12. index()
text = "Python Programming"
print("index():", text.index("Program"))

# 13. count()
text = "banana"
print("count():", text.count("a"))

# 14. startswith()
text = "Python Programming"
print("startswith():", text.startswith("Python"))

# 15. endswith()
text = "Python Programming"
print("endswith():", text.endswith("ing"))

# 16. isalpha()
text = "Python"
print("isalpha():", text.isalpha())

# 17. isdigit()
text = "12345"
print("isdigit():", text.isdigit())

# 18. isalnum()
text = "Python123"
print("isalnum():", text.isalnum())

# 19. isspace()
text = "   "
print("isspace():", text.isspace())