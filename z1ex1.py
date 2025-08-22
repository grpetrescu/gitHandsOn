#exercitiul 1

#The Fibonacci sequence is defined as follows:
# 𝑓_0 = 0, 𝑓_1  =1, 𝑓_𝑛  = 𝑓_(𝑛−1)  + 𝑓_(𝑛−2) 

#Write a script which:
# - prints all the Fibonacci terms up to a given n
# - computes the sum and the average of the first n Fibonacci terms 
def fibbonacci(n):
    a=0
    b=1
    if n<0:
        print('introduceti un numar valid')
    elif n==1:
        print(a) 
    elif n==2:
        print(a, b)
    else:
        print(a)
        for i in range(1, n):
            c=a+b
            a=b
            b=c
            print(c)


def fibonaccisumavg(n):
    a=0
    b=1
    sum=0
    if n<0:
        print('introduceti un numar valid')
    elif n==1:
        print(0, 0) 
        return
    elif n==2:
        print(1, 0.5)
        return
    else:
        for i in range(1, n):
            c=a+b
            a=b
            b=c
            sum+=c
    print('Sum is: ', sum)
    print('Average is: ', sum/n)

fibbonacci(4)
fibonaccisumavg(4)
    
#Bonus requirement: assess the dependency of the sum and the average
# on the highest term in the sequence

