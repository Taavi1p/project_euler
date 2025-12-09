#question 2 - alternative
#after proving that F(n) = 4F(n-3) + F(n-6)
%%time

a = 2
b = 8
sum = 2

while b < 4000001:
  sum += b
  a, b = b, 4*b + a

print(sum)