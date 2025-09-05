def removeDuplicate(entry):
    result = "".join(dict.fromkeys(entry))
    result2 = str(result)
    return result2

e = input("Enter a string")
print("We've remove the duplicate letter(s)")
print(removeDuplicate(e))
