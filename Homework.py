# Initialize dictionary
test_dict = {'Codingal' : 2, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}

# printing original dictionary
print("The original dictionary : " + str(test_dict))

# Intialize value
k = int(input("Enter k:"))

# Using loop
# Selective key values in dictionary
res = 0
for key in test_dict:
    if test_dict[key] == k:
        res = res + 1

# printing result
print("Frequency of k is : " + str(res))