# 1
class Car:
    def __init__(self, model, year, color):
        self.model = model
        self.year = year
        self.color = color

    def __str__(self):
        return f'{self.color.capitalize()} {self.year} {self.model}'

    def __repr__(self):
        return f'Car({repr(self.model)}, {repr(self.year)}, {repr(self.color)})'


vwbuzz = Car('ID.Buzz', 2024, 'red')
print(vwbuzz)        # Red 2024 ID.Buzz
print(repr(vwbuzz))  # Car('ID.Buzz', 2024, 'red')

# 2
from math import sqrt
class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        new_x = self.x + other.x
        new_y = self.y + other.y
        return Vector(new_x, new_y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        
        new_x = self.x - other.x
        new_y = self.y - other.y
        return Vector(new_x, new_y)

    def __mul__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        new_x = self.x * other.x
        new_y = self.y * other.y
        return new_x + new_y

    def __abs__(self):
        return sqrt(self.x ** 2 + self.y ** 2)

    def __repr__(self):
        x = repr(self.x)
        y = repr(self.y)
        return f'Vector({x}, {y})'

v1 = Vector(5, 12)
v2 = Vector(13, -4)
print(v1 + v2)      # Vector(18, 8)
print(v1 - v2)      # Vector(-8, 16)
print(v1 * v2)      # 17
print(abs(v1))      # 13.0

# 3
class Candidate:
    def __init__(self, name):
        self.name = name
        self.votes = 0
        
    def __iadd__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        
        self.votes += other
        return self

class Election:
    def __init__(self, candidates):
        self.candidates = candidates 
        
    def results(self):
        total_votes = 0
        most_votes = 0
        winning_candidate = ''
        
        for candidate in self.candidates:
            print(f'{candidate.name}: {candidate.votes} votes')
            total_votes += candidate.votes
            if candidate.votes > most_votes:
                most_votes = candidate.votes
                winning_candidate = candidate.name
        print()
        print(f'{winning_candidate} won: {(most_votes / total_votes) * 100}% of votes')
        
mike_jones = Candidate('Mike Jones')
susan_dore = Candidate('Susan Dore')
kim_waters = Candidate('Kim Waters')

candidates = {
    mike_jones,
    susan_dore,
    kim_waters,
}

votes = [
    mike_jones,
    susan_dore,
    mike_jones,
    susan_dore,
    susan_dore,
    kim_waters,
    susan_dore,
    mike_jones,
]

for candidate in votes:
    candidate += 1

election = Election(candidates)
election.results()