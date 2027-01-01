"""
@file: gamerpower.py
@brief: Communication with GamerPower api
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""
import re

class GamerPower:

    base_url = "https://www.gamerpower.com/api/giveaways?"

    def __init__(self):
        pass

    @staticmethod
    def get_title_pattern():
        return re.compile(r"^(?P<title>.+?)\s*\((?P<platform>[^()]+)\)(?:\s*(?:Key\s+)?Giveaway)?$", re.IGNORECASE)

    def get_base_url(self):
        return self.base_url

    def get_pc_games(self):
        return self.base_url + "platform=pc&type=game"
