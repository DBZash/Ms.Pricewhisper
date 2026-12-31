"""
@file msPriceWhisper.py
@brief MissPriceWhisper class and initialization
@author DBZash
@date 2026-12-31
@version 0.3.1
"""

from bot.botCommands import *
from bot.botTasks import init_tasks

load_dotenv()
guild_id = os.getenv("SERVER_ID")
if guild_id is None:
    raise Exception("SERVER_ID not defined")
guild = discord.Object(id=guild_id)

class MissPriceWhisper(commands.Bot):
    """Class responsible for interacting with the bot
    """

    query_manager = None

    async def setup_hook(self) -> None:
        await self.query_manager.start()  # opens the shared aiohttp session
        await self.sync()
        init_tasks(self, self.query_manager, SQLiteManager()).start()

    async def sync(self):
        try:
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands')
        except Exception as err:
            print(f"failed to sync command: {err}")

    async def on_ready(self):
        """@brief In terminal, signal the bot is up and running
        """
        print(f'Pssst... I am {self.user}, live and ready!')

    async def close(self):
        if self.query_manager.alive():
            await self.query_manager.stop()
        await super().close()

def run():
    sql_manager = SQLiteManager()
    query_manager = QueryManager()
    try:
        intents = discord.Intents.default()
        client = MissPriceWhisper(command_prefix='!', intents=intents)
        client.query_manager = query_manager
        bot_token = os.getenv("BOT_TOKEN")
        if bot_token is None:
            raise Exception("BOT_TOKEN not defined")

        init_commands(client, guild=guild, query_manager=query_manager)
        client.run(bot_token)
    finally:
        sql_manager.close()
