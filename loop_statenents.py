
# for loop
fruits = ['apple', 'banana', 'cherry', 'grapes']

for frut in fruits:
    print(frut)
	
# for loop range

for i in range(1, 10):
    print(i)
text = "Python"
for i in text:
    print(i)


age = 32

# The test condition is always True
while age > 18:
    print('You can vote')
    break
i=0
while True:
    print(f"Iteration: {i}")
    i += 1
    if i == 5:
        print("Breaking the loop.")
        break

print("Loop has been terminated.")
