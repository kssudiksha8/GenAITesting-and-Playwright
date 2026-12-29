"""
Custom Exception in Python
Scenario: 
Marks should be between 0-100
Negative marks are invalid.
Marks greater than 100 are invalid
"""
# create own class of Exception
# Inherit parent class exception

class InvalidMarkException(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)