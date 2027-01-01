"""
@file: sessionManager.py
@brief: Session manager class
@author: DBZash
@date: 2027-01-01
@version: 1.0.0
"""

import aiohttp

class SessionManager:
    def __init__(self):
        self.session = None

    async def create(self) -> None:
        self.session = aiohttp.ClientSession()

    def get_session(self) -> aiohttp.ClientSession:
        return self.session

    async def close(self) -> None:
        if self.session and not self.session.closed:
            await self.session.close()
