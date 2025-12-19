#The sum of the squares of the first ten natural numbers is,

#The square of the sum of the first ten natural numbers is,

#Hence the difference between the sum of the squares of the first ten natural numbers and the square of the sum is .

#Find the difference between the sum of the squares of the first one hundred natural numbers and the square of the sum.


def euler_6(n):
    SquareOfSum= ((n*(n+1))/2)**2

    SumOfSquare= (n*(n+1)*(2*n+1))/6

    return abs(SumOfSquare - SquareOfSum)


print(euler_6(100))
