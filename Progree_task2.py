import timeit

#function to generate a fabinocci sequence up to n terms
def fibonacci(n):
    if n<=0:
        return []
    elif n==1:
        return [0]
    elif n==2:
        return [0,1]
    else:
        fib=[0,1]
        for i in range(2,n):
            fib.append(fib[i-1]+fib[i-2])
        return fib

#function to calculate the execution time of the fibonacci function
def calculate_time(n):
    start=timeit.default_timer()
    fibonacci(n)
    end=timeit.default_timer()
    return end-start

def main():
    n=int(input("Enter number of terms: "))
    if n<0:
        print("Please enter a positive integer")
    else:
        print("Fibonacci sequence: ",fibonacci(n))
        print("Execution time: ",calculate_time(n))

main()        
