import telebot
from telebot import types

# ===== CONFIG =====
TOKEN = "YOUR_BOT_TOKEN_HERE"   # Replace with your bot token
MIN_INVEST = 10
bot = telebot.TeleBot(TOKEN)

# ===== TEMPORARY STORAGE =====
users = {}
portfolios = {}

# ===== MENUS =====
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("💰 Invest", "📊 My Portfolio")
    markup.row("📄 Info", "⚙️ Account")
    return markup

def visitor_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🔑 Login", "🆕 Register")
    markup.row("ℹ️ Info")
    return markup

# ===== START COMMAND =====
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    if user_id in users:
        bot.send_message(message.chat.id,
                         f"Welcome back, {users[user_id]['name']}! 🤖\nYou are in the Advance Crypto Trading Robot Club.",
                         reply_markup=main_menu())
    else:
        bot.send_message(message.chat.id,
                         "👋 Welcome to Advance Crypto Trading Robot 🤖 Club!\n\nPlease register or login to continue.",
                         reply_markup=visitor_menu())

# ===== MESSAGE HANDLER =====
@bot.message_handler(func=lambda m: True)
def handle_message(message):
    text = message.text.strip().lower()
    user_id = message.from_user.id

    # Visitor options
    if text == "🔑 login":
        bot.send_message(message.chat.id, "Enter your username to login:")
        bot.register_next_step_handler(message, login_step)
    elif text == "🆕 register":
        bot.send_message(message.chat.id, "Enter your full name to register:")
        bot.register_next_step_handler(message, register_step)
    elif text == "ℹ️ info" or text == "📄 info":
        bot.send_message(message.chat.id,
                         f"💡 *Advance Crypto Trading Robot 🤖 Club*\n\n"
                         f"🚀 Automated crypto trading system.\n"
                         f"💰 Minimum investment: ${MIN_INVEST}\n"
                         f"🧠 Smart AI-based analysis.\n\n"
                         f"Join and start your trading journey!",
                         parse_mode="Markdown")
    # Logged-in options
    elif text == "💰 invest":
        if user_id not in users:
            bot.send_message(message.chat.id, "⚠️ Please login or register first.", reply_markup=visitor_menu())
        else:
            bot.send_message(message.chat.id, f"Enter investment amount in USD (minimum ${MIN_INVEST}):")
            bot.register_next_step_handler(message, invest_step)
    elif text == "📊 my portfolio":
        if user_id in portfolios:
            portfolio = portfolios[user_id]
            bot.send_message(message.chat.id,
                             f"📈 Your Portfolio Summary:\n"
                             f"Total Invested: ${portfolio['invested']}\n"
                             f"Current Balance: ${portfolio['balance']}\n"
                             f"Profit: ${portfolio['profit']}")
        else:
            bot.send_message(message.chat.id, "You have no active investments yet.")
    elif text == "⚙️ account":
        if user_id in users:
            bot.send_message(message.chat.id, f"👤 Account Info:\nName: {users[user_id]['name']}\nID: {user_id}")
        else:
            bot.send_message(message.chat.id, "⚠️ You are not logged in.")
    else:
        bot.send_message(message.chat.id, "❓ I didn’t understand that. Use the menu below.", reply_markup=main_menu() if user_id in users else visitor_menu())

# ===== LOGIN =====
def login_step(message):
    username = message.text.strip()
    user_id = message.from_user.id
    if user_id in users and users[user_id]['name'].lower() == username.lower():
        bot.send_message(message.chat.id, f"✅ Welcome back, {username}!", reply_markup=main_menu())
    else:
        bot.send_message(message.chat.id, "❌ User not found. Please register first.", reply_markup=visitor_menu())

# ===== REGISTER =====
def register_step(message):
    name = message.text.strip()
    user_id = message.from_user.id
    users[user_id] = {"name": name}
    portfolios[user_id] = {"invested": 0, "balance": 0, "profit": 0}
    bot.send_message(message.chat.id, f"✅ Welcome, {name}! You are now registered in Advance Crypto Trading Robot 🤖 Club.",
                     reply_markup=main_menu())

# ===== INVEST =====
def invest_step(message):
    user_id = message.from_user.id
    try:
        amount = float(message.text.strip())
        if amount < MIN_INVEST:
            bot.send_message(message.chat.id, f"⚠️ Minimum investment is ${MIN_INVEST}. Try again.")
            return
        portfolios[user_id]['invested'] += amount
        portfolios[user_id]['balance'] += amount * 1.05  # 5% instant profit demo
        portfolios[user_id]['profit'] += amount * 0.05
        bot.send_message(message.chat.id,
                         f"💸 Investment of ${amount:.2f} successful!\nYour updated balance is ${portfolios[user_id]['balance']:.2f}.",
                         reply_markup=main_menu())
    except ValueError:
        bot.send_message(message.chat.id, "❌ Invalid amount. Please enter a number.", reply_markup=main_menu())

# ===== START BOT =====
if __name__ == "__main__":
    print("🤖 Advance Crypto Trading Robot (Advanced Version) Running...")
    bot.infinity_polling()

