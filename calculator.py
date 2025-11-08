
class Calculator:
    def __init__(self, op1: float, op2: float):
        self.op1 = op1
        self.op2 = op2

    def sum(self):
        return self.op1 + self.op2

    def subtract(self):
        return self.op1 - self.op2


    def multiply(self):
        return self.op1 * self.op2

    def divide(self):
        if self.op2 == 0:
            if self.op1 == 0:
                return float('nan')  # 0/0 → nieokreślone
            elif self.op1 > 0:
                return float('inf')  #dodatnianieskończoność
            else:
                return float('-inf')  #ujemnanieskończoność
        return self.op1 / self.op2


#przykładywywołania

if __name__ == "__main__":
    calculator1 = Calculator(op1=2, op2=5)
    calculator2 = Calculator(op1=2, op2=0)
    calculator3 = Calculator(op1=0, op2=0)

    print("Przykład 1 (2 i 5):")
    print("  Suma:", calculator1.sum())
    print("  Różnica:", calculator1.subtract())
    print("  Iloczyn:", calculator1.multiply())
    print("  Iloraz:", calculator1.divide())

    print("\nPrzykład 2 (2 i 0):")
    print("  Dzielenie:", calculator2.divide())

    print("\nPrzykład 3 (0 i 0):")
    print("  Dzielenie:", calculator3.divide())

