"""
@file: botValues.py
@brief: Useful values (constants and variables) for the bot
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""

import os
from dotenv import load_dotenv

load_dotenv()
#--- Constants ---#
MAX_ITEMS = 50
MAX_CHARACTERS = 2000
TASK_LOOP_TIME = 6
GUILD_ID = os.getenv("SERVER_ID")
BOT_TOKEN = os.getenv("BOT_TOKEN")
ITAD_API_KEY = os.getenv("ITAD_API_KEY")

#--- Variables ---#
deal_channel_id = int(os.getenv("GIVEAWAY_CHANNEL_ID", "0"))
giveaway_role_id = os.getenv("GIVEAWAY_ROLE_ID")
