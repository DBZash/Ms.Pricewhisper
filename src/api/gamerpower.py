

class GamerPower:

    base_url = "https://www.gamerpower.com/api/giveaways?"

    def __init__(self):
        pass

    def get_base_url(self):
        return self.base_url

    def get_pc_games(self):
        return self.base_url + "platform=pc&type=game"
