import discord
import os
from discord.ext import commands
from flask import Flask
from threading import Thread

# Web server (needed for Render)
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run():
    app.run(host='0.0.0.0', port=10000)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Discord bot setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

ALLOWED_CHANNEL = 1477189198120489130
predictions = {}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def start(ctx):
    if ctx.channel.id != ALLOWED_CHANNEL:
        return
    predictions.clear()
    await ctx.send("Prediction started! Use !predict option")

@bot.command()
async def predict(ctx, *, choice):
    if ctx.channel.id != ALLOWED_CHANNEL:
        return
    predictions[ctx.author.id] = choice
    await ctx.send(f"{ctx.author.mention} predicted: {choice}")

@bot.command()
async def end(ctx):
    if ctx.channel.id != ALLOWED_CHANNEL:
        return

    if not predictions:
        await ctx.send("No predictions made.")
        return

    result = "📊 Results:\n"
    for user_id, choice in predictions.items():
        result += f"<@{user_id}> → {choice}\n"

    await ctx.send(result)
    predictions.clear()

keep_alive()
bot.run(os.environ['TOKEN'])
