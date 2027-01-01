"""
@file: invalidparam.py
@brief: class for Invalid Parameters Exception
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""

class InvalidParamException(Exception):
    """exception thrown whenever a user gave an invalid parameter to a command """
    def __init__(self, param, valid_params):
        super().__init__()
        self.param = param
        self.validParams = valid_params

    def __str__(self):
        return f"gave an invalid param -> {self.param}, param should be -> {self.validParams}"

    def prompt(self):
        return (f"Sorry but you gave me an invalid param -> {self.param}.\n"
                f"Please try again, a valid param should be -> {self.validParams}")
