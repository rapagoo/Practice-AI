class Calc:
    def add(self, num1, num2):
        return num1 + num2

    def sub(self, num1, num2):
        return num1 - num2

    def mul(self, num1, num2):
        return num1 * num2

    def div(self, num1, num2):
        return num1 / num2
    
def square(num):
    return num**2

def absolute(num):
    return num if num>0 else -num