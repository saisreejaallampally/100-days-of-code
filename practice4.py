# s="aabbcdeef"
# d={}
# for ch in s:
#     if ch in d:
#         d[ch]+=1
#     else:
#         d[ch]=1
# for ch in d:
#     if d[ch]==1:
#         print(ch)
#         break


# arr=[1,6,2,7,5,6,1]
# n=len(arr)
# k=3
# wind_sum=sum(arr[:k])
# max_sum=wind_sum
# l=0
# r=k-1
# while(r<n-1):
#     wind_sum=wind_sum-arr[l]
#     l+=1
#     r+=1
#     wind_sum=wind_sum+arr[r]
#     max_sum=max(wind_sum,max_sum)
# print(max_sum)


# arr=[5,2,9,7,3,1,2,8]
# n=len(arr)
# target=15
# l=0
# r=0
# sum=0
# maxlen=0
# while(r<n):
#     sum=sum+arr[r]
#     while(sum>target):
#         sum=sum-arr[l]
#         l+=1
#     if sum<=target:
#         maxlen=max(maxlen,r-l+1)
#     r+=1
# print(maxlen)


# s="pwwkew"
# n=len(s)
# l=0
# r=0
# a=set()
# maxlen=0
# while(r<n):
#     if s[r] not in a:
#         a.add(s[r])
#         if r-l+1>maxlen:
#             maxlen=r-l+1
#             start=l
#         r+=1
#     else:
#         a.remove(s[l])
#         l+=1
# print(s[start:start+maxlen])
# print(maxlen)


# arr = [2, 7, 11, 15]
# target = 9
# d={}
# for i in arr:
#     ele=target-i
#     if ele in d:
#         print(arr.index(i),arr.index(ele))
#     else:
#         d[i]=1
        
# arr=[2,7,6,9,5]
# target=7
# d={}
# for i in range(len(arr)):
#     ele=target-arr[i]
#     if ele in d:
#         print(i,d[ele])
#     else:
#         d[arr[i]]=i


# arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# maxsum=arr[0]
# for i in range(len(arr)):
#     currsum=0
#     for j in range(i,len(arr)):
#        currsum+=arr[j]
#        if currsum>maxsum:
#            maxsum=currsum
# print(maxsum)


# arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# currsum=arr[0]
# maxsum=arr[0]
# for i in range(1,len(arr)):
#        currsum=max(currsum+arr[i],arr[i])
#        if currsum>maxsum:
#            maxsum=currsum
# print(maxsum)

# arr=[-5,1,2,-3,9,-6,2,-7]
# currsum=arr[0]
# maxsum=arr[0]
# start=0
# end=0
# temp_start=0
# for i in range(1,len(arr)):
#     if arr[i]>currsum+arr[i]:
#         currsum=arr[i]
#         temp_start=i
#     else:
#         currsum=currsum+arr[i]
#     if currsum>maxsum:
#         maxsum=currsum
#         start=temp_start
#         end=i
# print(maxsum)
# print(arr[start:end+1])


# def greet():
#     print("hello world")
# greet()

# def welcome():
#     print("welcome to python programming")
# welcome()

# def square():
#     x=int(input())
#     sq=0
#     for i in range(x):
#         sq+=x
#     print(sq)
# square()

# def square():
#     x=int(input())
#     sq=x*x
#     return sq
# res=square()
# print(res)

# def addition(a,b):
#     sum=a+b
#     return sum
# res=addition(2,3)
# print(res)

# def addition(a,b):
#     print(a+b)
# addition(2,4)

# def multiply(a,b):
#     product=a*b
#     return product
# res=multiply(2,4)
# print(res)

# def details(name,age,course):
#     print("name",":",name)
#     print("age",":",age)
#     print("course",":",course)
# details("sai",21,"csm")
# details(name="sai",course="csm",age=21)

# def details(name,salary=50000):
#     print("name",":",name)
#     print("salary",":",salary)
# details("sai",60000)
# details("sreeja")

# def calculate_bill(price,quantity=1):
#     print("total bill :",price*quantity)
# calculate_bill(500,3)
# calculate_bill(200)

# def calculate_bill(price,quantity=1):
#     total_bill=price*quantity
#     return total_bill
# res1=calculate_bill(500,3)
# res2=calculate_bill(200)
# print(res1,res2)

# def analyze_marks(marks):
#     total=sum(marks)
#     average=total/len(marks)
#     highest=max(marks)
#     lowest=min(marks)
#     passed=0
#     for i in marks:
#         if i>40:
#             passed+=1
#     return total,average,highest,lowest,passed
# res=analyze_marks([85, 32, 76, 90, 25, 60, 45])
# print(res)

# def second_largest(arr):
#     max=arr[0]
#     sec_max=arr[0]
#     for i in arr:
#         if i>max:
#             sec_max=max
#             max=i
#         elif i>sec_max and i!=max:
#             sec_max=i
#     return "second max is",sec_max
# res=second_largest([10, 5, 20, 8, 20, 15])
# print(res)

# balance=5000
# def update_balance():
#     global balance
#     balance=balance+2000
#     return balance
# print(update_balance())
# print(update_balance())


# square=lambda x:x*x
# print(square(5))

# multiply=lambda a,b:a*b
# print(multiply(2,3))

# largest=lambda a,b:max(a,b)
# print(largest(4,5))

# largest=lambda a,b:a if a>b else b
# print(largest(9,8))

# negorpos=lambda num:"pos" if num>0 "neg" elif num<0 else "zero"

# negpos=lambda x:"pos" if x>0 else("neg" if x<0 else "zero")
# print(negpos(0))

# divisible=lambda x:"divisible" if x%3==0 and x%5==0 else("only by 3" if x%3==0 else ("only by 5" if x%5==0 else "not divisible"))
# print(divisible(50))

# nums=[5,2,9,4,3]
# squares=list(map(lambda x:x*x,nums))
# print(squares)

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(5))

# def sum(n):
#     if n==0 or n==1:
#         return n
#     else:
#         return n+sum(n-1)
# print(sum(5))

# def fibonacci(n):
#     if n==0 or n==1:
#         return n
#     else:
#         return fibonacci(n-1)+fibonacci(n-1)
# for i in range(8):
#     print(fibonacci(i),end=" ")

# def fibonacci(n):
#     if n==0 or n==1:
#         return n
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)
# for i in range(6):
#     print(fibonacci(i),end=" ")

# def sumofdigits(n):
#     if n<10:
#         return n
#     else:
#         return n%10+sumofdigits((n//10))
# print(sumofdigits(1234))

# def reverse(n):
#     if n<10:
#         return n
#     else:
#         return str(n%10)+str(reverse(n//10))
# print(reverse(8746))

# def rev(n,result=0):
#     if n==0:
#         return result
#     else:
#         return rev(n//10,result*10 + n%10)
# print(rev(1234))

# def count(n):
#     if n<10:
#         return 1
#     else:
#         return 1+count(n//10)
    
# print(count(1234))

# def palindromecheck(n,original,rev=0):
#     if n==0:
#         return n==original
#     else:
#         return palindromecheck(n//10,original,rev*10+n%10)
# if palindromecheck(1234,1234):
#     print("yes")
# else:
#     print("no")
