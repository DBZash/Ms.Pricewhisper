"""
@file: botValues.py
@brief: Useful values (constants and variables) for the bot
@author: DBZash
@date: 2026-12-31
@version: 0.5.0
"""

import os
from dotenv import load_dotenv

load_dotenv()
#--- Constants ---#
MAX_ITEMS = 50
MAX_CHARACTERS = 2000
TASK_LOOP_TIME = 6

#--- Variables ---#
deal_channel_id = int(os.getenv("GIVEAWAY_CHANNEL_ID", "0"))
