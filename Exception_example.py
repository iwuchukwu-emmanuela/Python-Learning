class ThisIsACustomeException(Exception):
    pass


sample_dict = {"a": 1}

print(sample_dict)
print(sample_dict["a"])

a = 1
b = 0

try:
    # if b == 0:
    #    raise ThisIsACustomeException
    
    c = a / b
    print("c is:", c)

except KeyError:
    print("Key not found")

except ZeroDivisionError:
    c = a / 1
    print("Entered zero division error block")

except ThisIsACustomeException:
    print("A custom exception occurred")

except Exception as e:
    print("A general exception/Error occurred")
finally:
    print("We've attained the finality block")
# print("c", c)
print("This brings us to an end")
