
ch = input("Enter a character: ")

if ch.isalpha():
    print("'" + ch + "' is an alphabet.")
else:
    print("'{}' is NOT an alphabet.".format(ch))