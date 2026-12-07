#1. 

#2
#1
#Stop
#1
#2


#2

# def total(n):
#     if n == 0:                   #This is the base case, when n is 0, we return 0. It stops the recursion beacause we don't want to add anything to the total when n is 0.
#         return 0

#     return n + total(n - 1)

#3

# def count(n):
#     if n == 0:
#         return

#     count(n - 1)   #Not n + 1 ---------------------------------------------
#                                                                           |
#                                                                           |
#now when we will call with count(2), the function will call. But when at n + 1 it will not reach the base case and will keep calling itself until it reaches n = 0. At that point, it will never return and the recursion will run infinite times.

#4

# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))



#5

# def countdown(n):
#     if n == 0:
#         print("Done!")
#         return

#     print(n)
#     countdown(n - 1)

# countdown(3)



#6

# def count_up(n):
#     if n == 0:
#         return

#     count_up(n - 1)
#     print(n)
# count_up(4)

#7

# def sum_to(n):
#     if n == 0:
#         return 0

#     return n + sum_to(n - 1)
# sum = sum_to(5)
# print(sum)

#8

# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# fact = factorial(4)
# print(fact)

#--------------------------------------------------------------------------------------------------------------------------------

# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# fact = factorial(4)
# print(fact)


# number = int(input("Enter a number: "))
# def factorial(n):
#     global number
#     number = n
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# num = factorial(number)
# print(f"The factorial of {number} is {num}")


# count = 0 
# def fun(n,count):
#     if n == 0:
#         return
#     count += 1
#     print(count)
#     fun(n-1,count)
# fun(4,count)

#----------------------------------------------------------------------------------------------------------------------------------

#9

# def digit_sum(n):
#     if n == 0:
#         return 0

#     return n % 10 + digit_sum(n // 10)
# digit = digit_sum(1234)
# print(digit)

#10

# def power(base, exp):
#     if exp == 0:
#         return 1

#     return base * power(base, exp - 1)
# p = power(2, 3)
# print(p)

#11

# def count_digits(n):
#     if n == 0:
#         return 0

#     return 1 + count_digits(n // 10)
# print(count_digits(12345))

#12

# def reverse_text(text):
#     if len(text) == 0:
#         return text

#     return text[-1] + reverse_text(text[:-1])
# print(reverse_text("Hello"))

#13

# def fibonacci(n):
#     if n <= 1:
#         return n

#     return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(6))  

#14

# def max_digit(n):
#     if n < 10:
#         return n

#     last_digit = n % 10
#     max_of_rest = max_digit(n // 10)

#     return max(last_digit, max_of_rest)
# print(max_digit(58392))  

#15

# mystery(4)= 3
# mystery(0)= 0
# mystery(1)= 1
# mystery(2)= 1


#16  This function gives the wrong result for factorial(0). Fix the base case.

# def factorial(n):
#     if n == 0:
#         return 0

#     return n * factorial(n - 1)




# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)


#17 The function below never changes n. Rewrite it so it counts down to 0 and stops.

# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n)





# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n-1)


#18 Explain what may happen if a recursive function makes too many nested calls. Name the Python error that can occur. Give one reason a loop may be a better choice for a very large counting task.

# If a recursive function makes too many nested calls, it can lead to a stack overflow error. The Python error that can occur is "RecursionError". A loop may be a better choice for a very large counting task because it doesn't use the call stack and therefore doesn't risk hitting the recursion limit.











def a(m,n):
    if m==n:
        return n
    return a(m,n)
print(a(12,18))
