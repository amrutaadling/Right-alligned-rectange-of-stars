n = int(input('Enter a number: '))

space = n-1
star = n

while space>= 0:
    print(" "*space + '*'*star)
    space-=1
