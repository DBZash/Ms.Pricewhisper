"""
@file: configValues.py
@brief: Useful values (constants and variables) used throughout the project
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""

import os
from dotenv import load_dotenv

load_dotenv()

#--- Time related constants ---#
DAY = 86400
HOUR = 3600
WEEK = 604800

#--- Process related constants ---#
BOT_TOKEN = os.getenv("BOT_TOKEN")
DB_PATH = os.getenv("DB_PATH")
FRESH_GAME = 10800
GUILD_ID = os.getenv("SERVER_ID")
ITAD_API_KEY = os.getenv("ITAD_API_KEY")
MAX_ITEMS = 50
MAX_CHARACTERS = 2000
TASK_LOOP_TIME = 6

#--- Variables ---#
deal_channel_id = int(os.getenv("GIVEAWAY_CHANNEL_ID", "0"))
giveaway_role_id = os.getenv("GIVEAWAY_ROLE_ID")
