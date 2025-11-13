#!/usr/bin/env python3
"""
Moon Read Auto-Update Catalog Bot
Automatically detects new posts and updates catalog!
"""

from telethon import TelegramClient, events
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
import csv
import logging
import asyncio
from datetime import datetime
import os

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ===== CONFIGURATION =====
# Telethon (for monitoring channel)
API_ID = 23598837
API_HASH = 'b0283b18614d8e4ce1707ece2bb3f9c3'
CHANNEL_ID = -1002256768971  # Your moon_read channel

# Telegram Bot (for catalog bot)
BOT_TOKEN = '8278022191:AAHK_mm_cVMwF5Hz-vDoKzOpzlRS8mPOXec'

# Files
CSV_FILE = 'titles_and_links_alphabetical.csv'
BACKUP_FILE = 'catalog_backup.csv'

# Global catalog
BOOKS = []


def load_catalog():
    """Load books from CSV file"""
    global BOOKS
    try:
        if os.path.exists(CSV_FILE):
            with open(CSV_FILE, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                BOOKS = list(reader)
            logger.info(f"✅ Loaded {len(BOOKS)} books from catalog")
        else:
            BOOKS = []
            logger.warning("⚠️ No catalog file found, starting fresh")
    except Exception as e:
        logger.error(f"❌ Error loading catalog: {e}")
        BOOKS = []


def save_catalog():
    """Save catalog to CSV (sorted alphabetically)"""
    global BOOKS
    try:
        # Backup existing file
        if os.path.exists(CSV_FILE):
            with open(CSV_FILE, 'r', encoding='utf-8') as f_in:
                with open(BACKUP_FILE, 'w', encoding='utf-8') as f_out:
                    f_out.write(f_in.read())
        
        # Sort alphabetically
        books_sorted = sorted(BOOKS, key=lambda x: x['title'].upper())
        
        # Save to CSV
        with open(CSV_FILE, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['title', 'link'])
            writer.writeheader()
            writer.writerows(books_sorted)
        
        logger.info(f"✅ Saved {len(books_sorted)} books to catalog")
        return True
    except Exception as e:
        logger.error(f"❌ Error saving catalog: {e}")
        return False


def extract_title_from_text(text):
    """Extract book title from post text"""
    if not text:
        return None
    
    # Look for 📖 emoji followed by title
    if '📖' in text:
        parts = text.split('📖')
        if len(parts) > 1:
            title_part = parts[1].strip()
            # Get text before 🖋️ or newline
            if '🖋️' in title_part:
                title = title_part.split('🖋️')[0].strip()
            else:
                title = title_part.split('\n')[0].strip()
            
            if title:
                return title
    
    return None


async def on_new_channel_post(event):
    """Called when new post detected in channel"""
    message = event.message
    
    # Extract title
    title = extract_title_from_text(message.message)
    
    if not title:
        logger.info("⏭️ Post without book title, skipping...")
        return
    
    # Get channel username or create link
    try:
        channel = await event.get_chat()
        if hasattr(channel, 'username') and channel.username:
            link = f"https://t.me/{channel.username}/{message.id}"
        else:
            # For private channels, use public link format
            link = f"https://t.me/moon_read/{message.id}"
    except:
        link = f"https://t.me/moon_read/{message.id}"
    
    # Check if already in catalog
    existing = [b for b in BOOKS if b['link'] == link]
    if existing:
        logger.info(f"⏭️ Book already in catalog: {title}")
        return
    
    # Add to catalog
    new_book = {
        'title': title,
        'link': link
    }
    BOOKS.append(new_book)
    
    # Save catalog
    if save_catalog():
        logger.info(f"🎉 NEW BOOK ADDED: {title}")
        logger.info(f"   Link: {link}")
        logger.info(f"   Total books: {len(BOOKS)}")
    else:
        logger.error(f"❌ Failed to save catalog")


# ===== TELEGRAM BOT HANDLERS =====

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send welcome message"""
    welcome_text = f"""
🌙 **Welcome to Moon Read Catalog Bot!** 📚

I can help you find novels from our collection of **{len(BOOKS)}+ EPUBs**!

**How to use:**

🔍 **Search for a book:**
`/search tempest`

📋 **Browse full catalog:**
`/katalog` or `KATALOG`

📖 **Random book:**
`/random`

🔄 **Refresh catalog:**
`/refresh`

📊 **Catalog stats:**
`/stats`

**✨ Auto-Update Feature:**
Catalog automatically updates when new novels are posted!

Start searching now! 🚀
"""
    await update.message.reply_text(welcome_text, parse_mode='Markdown')


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show catalog statistics"""
    total = len(BOOKS)
    
    # Count by first letter
    letter_counts = {}
    for book in BOOKS:
        first_letter = book['title'][0].upper()
        if first_letter.isalpha():
            letter_counts[first_letter] = letter_counts.get(first_letter, 0) + 1
        else:
            letter_counts['#'] = letter_counts.get('#', 0) + 1
    
    message = f"""
📊 **Catalog Statistics**

📚 Total Books: **{total}**

🔤 **Books by Letter:**
"""
    
    for letter in sorted(letter_counts.keys()):
        if letter != '#':
            message += f"• {letter}: {letter_counts[letter]} books\n"
    
    if '#' in letter_counts:
        message += f"• Numbers/Others: {letter_counts['#']} books\n"
    
    message += f"\n⏰ Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    message += f"\n\n🔄 Catalog auto-updates when new novels are posted!"
    
    await update.message.reply_text(message, parse_mode='Markdown')


async def refresh_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Refresh catalog from file"""
    load_catalog()
    await update.message.reply_text(
        f"✅ Catalog refreshed!\n\n"
        f"📚 Total books: **{len(BOOKS)}**",
        parse_mode='Markdown'
    )


async def search_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Search for books"""
    if not context.args:
        await update.message.reply_text(
            "❌ Please provide a search keyword!\n\n"
            "**Example:**\n"
            "`/search tempest`",
            parse_mode='Markdown'
        )
        return
    
    keyword = ' '.join(context.args).lower()
    results = [book for book in BOOKS if keyword in book['title'].lower()]
    
    if not results:
        await update.message.reply_text(
            f"📭 No books found for: **{keyword}**\n\n"
            "Try different keywords!",
            parse_mode='Markdown'
        )
        return
    
    limited_results = results[:20]
    
    message = f"🔍 **Search Results for: {keyword}**\n\n"
    message += f"Found **{len(results)}** book(s)\n"
    if len(results) > 20:
        message += f"_(Showing first 20 results)_\n"
    message += "\n"
    
    for i, book in enumerate(limited_results, 1):
        message += f"{i}. **{book['title']}**\n"
        message += f"   🔗 {book['link']}\n\n"
    
    if len(results) > 20:
        message += f"_...and {len(results) - 20} more results_"
    
    await update.message.reply_text(message, parse_mode='Markdown')


async def random_book(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a random book"""
    if not BOOKS:
        await update.message.reply_text("❌ Catalog is empty.")
        return
    
    import random
    book = random.choice(BOOKS)
    
    message = f"""
📖 **Random Book Recommendation**

**{book['title']}**

🔗 Read here: {book['link']}

Want another? Type `/random` again!
"""
    await update.message.reply_text(message, parse_mode='Markdown')


async def show_catalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show catalog menu"""
    keyboard = [
        [InlineKeyboardButton("🔤 A-E", callback_data='catalog_AE')],
        [InlineKeyboardButton("🔤 F-J", callback_data='catalog_FJ')],
        [InlineKeyboardButton("🔤 K-O", callback_data='catalog_KO')],
        [InlineKeyboardButton("🔤 P-T", callback_data='catalog_PT')],
        [InlineKeyboardButton("🔤 U-Z", callback_data='catalog_UZ')],
        [InlineKeyboardButton("🔢 Numbers & Others", callback_data='catalog_NUM')],
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    message = f"""
📚 **Moon Read Full Catalog**

Total Books: **{len(BOOKS)}**

Select a section to browse:
"""
    
    await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')


async def catalog_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle catalog button clicks"""
    query = update.callback_query
    await query.answer()
    
    section = query.data.replace('catalog_', '')
    
    ranges = {
        'AE': ('A', 'E'),
        'FJ': ('F', 'J'),
        'KO': ('K', 'O'),
        'PT': ('P', 'T'),
        'UZ': ('U', 'Z'),
        'NUM': ('#', '#')
    }
    
    if section not in ranges:
        return
    
    start, end = ranges[section]
    
    if section == 'NUM':
        filtered = [b for b in BOOKS if not b['title'][0].upper().isalpha()]
    else:
        filtered = [b for b in BOOKS if start <= b['title'][0].upper() <= end]
    
    if not filtered:
        await query.edit_message_text("📭 No books found in this section.")
        return
    
    limited = filtered[:20]
    
    message = f"📚 **Catalog: {section}**\n\n"
    message += f"Found **{len(filtered)}** book(s)\n"
    if len(filtered) > 20:
        message += f"_(Showing first 20)_\n"
    message += "\n"
    
    for i, book in enumerate(limited, 1):
        message += f"{i}. **{book['title']}**\n"
        message += f"   🔗 {book['link']}\n\n"
    
    if len(filtered) > 20:
        message += f"\n_...and {len(filtered) - 20} more books_"
    
    keyboard = [[InlineKeyboardButton("⬅️ Back", callback_data='back_catalog')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(message, reply_markup=reply_markup, parse_mode='Markdown')


async def back_catalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Go back to catalog menu"""
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("🔤 A-E", callback_data='catalog_AE')],
        [InlineKeyboardButton("🔤 F-J", callback_data='catalog_FJ')],
        [InlineKeyboardButton("🔤 K-O", callback_data='catalog_KO')],
        [InlineKeyboardButton("🔤 P-T", callback_data='catalog_PT')],
        [InlineKeyboardButton("🔤 U-Z", callback_data='catalog_UZ')],
        [InlineKeyboardButton("🔢 Numbers & Others", callback_data='catalog_NUM')],
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    message = f"""
📚 **Moon Read Full Catalog**

Total Books: **{len(BOOKS)}**

Select a section to browse:
"""
    
    await query.edit_message_text(message, reply_markup=reply_markup, parse_mode='Markdown')


async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle plain text messages"""
    text = update.message.text
    
    if text.lower() == 'katalog':
        await show_catalog(update, context)


async def main():
    """Start both bots"""
    print("=" * 70)
    print("🤖 MOON READ AUTO-UPDATE CATALOG BOT")
    print("=" * 70)
    print("✨ Features:")
    print("   • Auto-detects new channel posts")
    print("   • Auto-updates catalog")
    print("   • Search & browse catalog")
    print("=" * 70)
    
    # Load existing catalog
    print("\n📚 Loading catalog...")
    load_catalog()
    print(f"✅ Loaded {len(BOOKS)} books")
    
    # Create Telethon client (for monitoring channel)
    print("\n🔍 Starting channel monitor...")
    telethon_client = TelegramClient('catalog_monitor', API_ID, API_HASH)
    await telethon_client.start()
    
    # Register event handler for new posts
    @telethon_client.on(events.NewMessage(chats=CHANNEL_ID))
    async def handler(event):
        await on_new_channel_post(event)
    
    print("✅ Channel monitor active!")
    
    # Create Telegram Bot application
    print("\n🤖 Starting catalog bot...")
    bot_app = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers
    bot_app.add_handler(CommandHandler("start", start))
    bot_app.add_handler(CommandHandler("search", search_command))
    bot_app.add_handler(CommandHandler("random", random_book))
    bot_app.add_handler(CommandHandler("katalog", show_catalog))
    bot_app.add_handler(CommandHandler("stats", stats_command))
    bot_app.add_handler(CommandHandler("refresh", refresh_command))
    bot_app.add_handler(CallbackQueryHandler(catalog_callback, pattern='^catalog_'))
    bot_app.add_handler(CallbackQueryHandler(back_catalog, pattern='^back_catalog$'))
    bot_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message))
    
    print("✅ Catalog bot active!")
    
    print("\n" + "=" * 70)
    print("✅ ALL SYSTEMS RUNNING!")
    print("=" * 70)
    print("👀 Monitoring channel for new posts...")
    print("🤖 Catalog bot ready for users!")
    print("=" * 70)
    print("\nBot is running! Press Ctrl+C to stop.\n")
    
    # Run bot
    async with bot_app:
        await bot_app.initialize()
        await bot_app.start()
        await bot_app.updater.start_polling(allowed_updates=Update.ALL_TYPES)
        
        # Keep running
        await telethon_client.run_until_disconnected()


if __name__ == '__main__':
    asyncio.run(main())
