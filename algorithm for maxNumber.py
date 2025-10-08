maxNumber = 0
num = (12, 56, 32, 89, 21, 100)
# loop through the list (eg iteration)
for x is range(len(num)):
    # Checking to see if elements of the list are greater than maxNumber
    if (num[x] > maxNumber):

        maxNumber = num(x)

# output maxNumber
print(maxNumber)
