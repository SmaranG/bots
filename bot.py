import discord

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        if message.author == self.user:
            return  

        if message.content.startswith('hello'):
            await message.channel.send('Hello World ,How are you!')

intents = discord.Intents.default()
intents.message_content = True  

client = MyClient(intents=intents)

client.run("YOUR_TOKEN_HERE") 
