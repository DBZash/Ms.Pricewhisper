# Ms.Pricewhisper
<p> Ms.Pricewhisper is a little Discord bot that watches game prices so you don't have to. Just give it a title, and it will tell you where it is the cheapest among authorized resellers. </p>

<p>If you don't like asking for games one by one, you can give it up to 50 games to track with your own conditions as part of your "wishlist". It will be able to give you reports on the lot of them.</p>

Here's an example from my own server for your trouble (prices might be outdated by the time you check)
```
/watch game: Dispatch rule_type: below threshold: 24
```
> Got it, I'll keep an eye out on prices for **Dispatch** just for you 🤭 !
```
> /whisper
```
> [Dispatch](https://itad.link/019a0c46-4a66-723f-87c7-4c984354f040/?app=wrw1eb) is currently **€23.19** (20% off) at Steam

or if you just want a regular check

```
/check game: Split Fiction
```
> [Split Fiction](https://itad.link/01956c30-7295-7026-a86a-999d0fe9d73b/?app=wrw1eb) is currently **€29.99** (40% off) at Epic Game Store

## Free game giveaways

<p> It also keeps an eye out for free PC games. Every 6 hours it checks for giveaways, and when something new shows up it posts it in the channel of your choice, along with the ones you can still redeem. No command needed, and it can ping a role if you want it to.</p>

## Disclaimer

<p> It's more of a fun/educational project for me than anything else, don't expect massive updates or heavy support. I work on it to jog my API and SQLite knowledge in my spare time if and when I feel like it, but as things stand it's already pretty useful!</p>

<p>You can expand on it or make it your own by furnishing your own environment variables</p>

```dotenv
BOT_TOKEN="???"
SERVER_ID="???"
ITAD_API_KEY="???"
DB_PATH="???"
GIVEAWAY_CHANNEL_ID="???"
GIVEAWAY_ROLE_ID="???"
```
<p><code>GIVEAWAY_CHANNEL_ID</code> is where the giveaways get posted, <code>GIVEAWAY_ROLE_ID</code> is the role to ping (optional, leave the line out if you don't want pings).</p>

## Requirements
- [Discord.py](https://pypi.org/project/discord.py/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## APIs Used
- [IsThereAnyDeal](https://isthereanydeal.com/apps/)
- [GamerPower](https://www.gamerpower.com/api-read)

## What's next?

<p> The "free games giveaway" notifications I had in mind are now in. Since I don't really feel like dropping the bot just yet, here's what could come next.</p>

## Things I might add in the future (no promises)

1. Backup api for deals just in case (maybe GGDeals)
2. Documentation (To make further expansion easier, it just does not feel big enough yet to justify it)

### Credits

ZUE Jack-Arthur (DBZash)
