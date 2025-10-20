import discord
import random
from discord.ext import commands
import datetime
import requests 
import base64 as b64
import time
import asyncio
 
silence_cooldown = []
 
 
intents = discord.Intents.default()
intents.guilds = True
intents.message_content = True  # Necessary for commands to work
intents.members = True
 
bot = commands.Bot(command_prefix='!', intents=intents)
@bot.event
 
async def on_ready():
    print("Skebot has arrived.")
 
@bot.event
async def on_message(message):
        if message.author == bot.user:
            return
        else:
            if "w skebot" in message.content.lower():
                await message.add_reaction("❤️")
 
            if bot.user in message.mentions and "is this true" in message.content.lower() or "is ts true" in message.content.lower():
                choices = ['yes', 'no', 'maybe', 'idk']
                await message.reply(random.choice(choices))
        print(f'message from {message.author}: {message.content}')
        await bot.process_commands(message)
 
@bot.command()
async def base64(ctx, arg1, arg2):
    if arg1 == "decode":
            try:
                base64_bytes = arg2.encode("ascii")
 
                sample_string_bytes = b64.b64decode(base64_bytes)
                sample_string = sample_string_bytes.decode("ascii")
                await ctx.reply(f"```decoded  base64: {sample_string}```")
            except:
                await ctx.reply("failed to decode")
    elif arg1 == "encode":
            try:
                sample_string_byte = arg2.encode("ascii")
 
                base64_byte = b64.b64encode(sample_string_byte)
                base64_strings = base64_byte.decode("ascii")
                await ctx.reply(f"```{arg2} in base64: {base64_strings}```")
            except:
                await ctx.reply("could not encode.")
 
 
async def cooldown(member):
 
    silence_cooldown.append(member)
    await asyncio.sleep(600)
    silence_cooldown.remove(member)
 
@bot.command()
async def silence(ctx):
 
    if ctx.message.reference:
        silenced = ctx.message.reference.resolved.author
        if silenced.id in silence_cooldown:
            await ctx.reply("that person was silenced too recently. wait until cooldown ends.")
        else:
            role = ctx.guild.get_role(1428483499933040811)
            await silenced.add_roles(role)
            await ctx.channel.send(f" {silenced.mention} has been silenced!")
            await asyncio.sleep(5)
            await silenced.remove_roles(role)
            asyncio.create_task(cooldown(silenced.id))
 
 
@bot.command()
async def av(ctx, arg1: discord.User):
    av = arg1.avatar
    av = await av.to_file()
    await ctx.reply(file = av)
 
bot.run(key)
 
