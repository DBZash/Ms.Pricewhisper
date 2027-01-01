"""
@file: toomanyrequests.py
@brief: class for Too many requests exception
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""

class TooManyRequestsException(Exception):
    """exception thrown whenever too many requests are made by a user"""
    def __init__(self, user):
        super().__init__()
        self.user = user

    def __str__(self):
        return f"Too many requests from {self.user} : ddos flag limit reached"

    def prompt(self):
        return f"@{self.user} Haven't we talked enough for now?"
