#print('gayaz\nkhasim')
#print("\tcurent\new\folder")
#print("\\tcurent\\new\\folder")
#print(r"\tcurent\new\folder")
# / is escape character
#write a function to check a number odd or even
#def check(num):
 #   if num%2 == 0:
  #      print("even")
   # else:
    #    print("odd")
#check(10)

# dict={
# "name":"gayaz",
# "gender":"male",
# "age":20,
# "courses":["python","java","DS"]
# }
# dict["name"]="Khasim"
# dict.update({"age":"45"})
# print(dict)

# def count(*args):
#     print(type(args))
# count(1,2,3,4,5)

# def dicts(**kwargs):
#     print(type(kwargs))
# dicts(name="gayaz",age=20,gender="male")

# def default(gender,age,name="gayaz"):
#     print(name,age,gender)

#OOPS
# l=[1,2,3]
# s="string"
# len(l)
# len(s)

#take a string as input and remove first and last word and print in reverse
# x="gayaz"
# x=x[1:-1]
# x=x[::-1]
# print(x)

# while True:
#     print("hi")

x=int(input())
sum=0
for i in range(1,x+1):
    sum+=i
print(sum)
