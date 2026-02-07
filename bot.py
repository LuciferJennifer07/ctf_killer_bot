from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)
import base64, codecs, hashlib

import os
TOKEN = os.environ.get("7783738470:AAFlRV5Und1M_sNCuCf_JSMk0YL2pdzrg7A")

# TOKEN = "8307381140:AAGlqljkz3ymsL1_R-vzoITb0pq_J_YNOvA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏴‍☠️ CTF Helper Bot\n"
        "Use /help to see commands\n"
        "Educational use only"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/decode base64 <text>\n"
        "/decode hex <text>\n"
        "/decode rot13 <text>\n"
        "/hash <hash>\n"
        "/crack <hash>\n"
        "/hint <crypto|web|forensics|reverse|osint>\n"
        "/ctf"
    )

async def decode(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        method = context.args[0]
        text = " ".join(context.args[1:])

        if method == "base64":
            result = base64.b64decode(text).decode()
        elif method == "hex":
            result = bytes.fromhex(text).decode()
        elif method == "rot13":
            result = codecs.decode(text, "rot_13")
        else:
            result = "Unsupported format"

        await update.message.reply_text(f"✅ Result:\n{result}")
    except:
        await update.message.reply_text("❌ Usage: /decode <type> <text>")

async def identify_hash(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        h = context.args[0]
        hashes = {
            32: "MD5",
            40: "SHA1",
            64: "SHA256",
            128: "SHA512"
        }
        await update.message.reply_text(
            f"🔐 Hash Type: {hashes.get(len(h), 'Unknown')}"
        )
    except:
        await update.message.reply_text("Usage: /hash <hash>")

async def crack_hash(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        target = context.args[0]

        with open("wordlist.txt", "r") as f:
            for word in f:
                word = word.strip()

                if hashlib.md5(word.encode()).hexdigest() == target:
                    await update.message.reply_text(f"✅ Cracked (MD5): {word}")
                    return
                if hashlib.sha1(word.encode()).hexdigest() == target:
                    await update.message.reply_text(f"✅ Cracked (SHA1): {word}")
                    return
                if hashlib.sha256(word.encode()).hexdigest() == target:
                    await update.message.reply_text(f"✅ Cracked (SHA256): {word}")
                    return

        await update.message.reply_text("❌ Not found in wordlist")
    except:
        await update.message.reply_text("Usage: /crack <hash>")

async def hint(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        cat = context.args[0].lower()
        hints = {
            "crypto": "Check Base64, Hex, ROT encodings first.",
            "web": "Inspect source, cookies, parameters.",
            "forensics": "Use strings, file headers, EXIF.",
            "reverse": "Look at strings, main(), hardcoded values.",
            "osint": "Use Google dorks, metadata, reverse image search."
        }

        await update.message.reply_text(
            f"🧠 Hint ({cat.upper()}):\n{hints.get(cat, 'Unknown category')}"
        )
    except:
        await update.message.reply_text("Usage: /hint <category>")

async def ctf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏴‍☠️ CTF Categories:\nCrypto | Web | Forensics | Reverse | OSINT"
    )

app = ApplicationBuilder().token(TOKEN).job_queue(None).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("decode", decode))
app.add_handler(CommandHandler("hash", identify_hash))
app.add_handler(CommandHandler("crack", crack_hash))
app.add_handler(CommandHandler("hint", hint))
app.add_handler(CommandHandler("ctf", ctf))

print("✅ CTF Helper Bot is running...")
app.run_polling()

