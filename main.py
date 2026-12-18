import discord
import os
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "key bot ONLINE!"

def run():
    app.run(host='0.0.0.0', port=8080)

Thread(target=run).start()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Bot {client.user} udah ONLINE!')

@client.event
async def on_member_join(member):
    channel = member.guild.system_channel
    if channel:
        embed = discord.Embed(
            title=f"Selamat Datang, {member.name}! 🎉",
            description=f"Hai {member.mention}, selamat datang di **{member.guild.name}**!\n\nKamu member ke-{member.guild.member_count}!",
            color=discord.Color.green()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        await channel.send(embed=embed)

client.run(os.environ['TOKEN'])
