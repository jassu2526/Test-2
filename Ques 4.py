#4 celsius to fahrenheit
celsius = [10,20,30,40,50]
fahrenheit = list(map(lambda x:(x*9/5)+32, celsius))
n = list(filter(lambda f:f>100, fahrenheit))
print(fahrenheit)
print(n)
