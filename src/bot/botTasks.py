"""
@file botTasks.py
@brief background tasks and reactions of the bot
@author DBZash
@date 2026-12-31
@version 0.1.0
"""

import time
from datetime import datetime
from discord.ext import tasks, commands
from bot.botUtility import *
from api.queryManager import QueryManager
from sql.sqliteManager import SQLiteManager

def init_tasks(client : commands.Bot, query_manager : QueryManager, sql_manager : SQLiteManager):

    def _giveaway_message_builder(giveaways_data : dict, keyset : set[int], set_type : str = "new") -> str :
        lines = []
        match set_type:
            case "new":
                lines.append("**Psst... [insert_role] I have a new wave of giveaways for you :face_with_hand_over_mouth: :**\n")
            case "kept":
                lines.append("\nAlso these ones are still available if you didn't redeemed them yet:\n")
            case _:
                pass

        for key in keyset:
            lines.append(f"[{giveaways_data[key]["title"]}]({giveaways_data[key]["url"]}) can be redeemed to play on {giveaways_data[key]["store"]} ")
            date = giveaways_data[key]["end_date"] != "N/A"
            if date != "N/A":
                lines.append(f"until {datetime.strptime(date, '%Y-%m-%d %H:%M')}")
            lines.append(".\n")
        return "".join(lines)

    @tasks.loop(hours=TASK_LOOP_TIME)
    async def giveaways_tasks():
        try:
            api_data = await query_manager.fetch_giveaways_data()
            db_data = sql_manager.consult_giveaways()
            if db_data == api_data:
                return
            elif api_data[-1]:
                sql_manager.delete_giveaways()
                return

            #Defining what changed
            new_keys = api_data.keys() - db_data.keys()
            lost_keys = db_data.keys() - api_data.keys()
            kept_keys = api_data.keys() & db_data.keys()

            #Database operations
            sql_manager.delete_giveaways(lost_keys)

            for key in new_keys:
                sql_manager.insert_giveaway(giveaway_id=key, title=api_data[key]["title"],
                    store=db_data[key]["store"],url=api_data[key]["url"], end_date=api_data[key]["end_date"])

            #Decide to message or not
            if new_keys or lost_keys:
                message = (_giveaway_message_builder(giveaways_data=api_data, keyset=new_keys, set_type="new")
                           + _giveaway_message_builder(giveaways_data=api_data, keyset=kept_keys, set_type="kept"))
                channel = client.get_channel(deal_channel_id)
                await send_long(channel.send(), message)


        except Exception as e:
            print(e)
            giveaways_tasks.cancel()
            print(f"Task cancelled, I'll try again in {RESTART_TIME} seconds.")
            time.sleep(RESTART_TIME)
            giveaways_tasks.restart()