"""Practice: Properties and encapsulation."""

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

temperature = Temperature(0)
assert temperature.fahrenheit == 32
temperature.celsius = 100
assert temperature.fahrenheit == 212
try:
    temperature.celsius = -300
except ValueError:
    assert temperature.celsius == 100
else:
    raise AssertionError("invalid temperature accepted")

print("PASS: Properties and encapsulation")
