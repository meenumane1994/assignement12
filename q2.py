num = int(input("Enter a number: "))

for i in range(1, num + 1):
    if num % i == 0:
        print(i)

    '''
    Enter a number: 12
1
2
3
4
6
12'''