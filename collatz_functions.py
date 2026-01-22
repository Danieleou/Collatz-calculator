class Collatz:
    def __init__(self, number):
        self.number = number
    
    def path_collatz(self):
        number_copy = self.number
        self.path = [number_copy]
        while number_copy != 1:
            number_copy = self.next(number_copy)
            self.path.append(number_copy)
        return self.path
    
    def next(self, n):
        if n%2 == 0:
            return n//2
        else:
            return 3*n + 1
        
    def next_collatz(self):
        return self.next(self.number)
    
    def max_path_collantz(self):
        return max(self.path_collatz())
    
    def length_path_collatz(self):
        return len(self.path_collatz())