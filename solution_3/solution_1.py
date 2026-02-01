#question 3
#Largest prime factor
%%time

def prime_factors(number):

  for i in range(2, number):
    if number % i == 0:
      return prime_factors(number//i) + [i]
      counter += 1

  return [number]

print(max(prime_factors(600851475143)))
