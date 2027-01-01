"""
@file: botUtility.py
@brief: Common utility functions for the bot
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""

from config.configValues import *

async def send_long(send_order, text, limit=MAX_CHARACTERS):
    chunk = ""
    for line in text.split("\n"):  # Loop through the lines

        # Limit reached? Send what you have and clean-up
        if chunk and len(chunk) + len(line) + 1 > limit:
            await send_order(chunk)
            chunk = ""

        chunk = f"{chunk}\n{line}" if chunk else line  # Add the latest line from the loop
    if chunk:
        await send_order(chunk)  # Send whatever is left after the loop