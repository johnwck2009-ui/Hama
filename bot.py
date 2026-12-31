import logging
import os
import random

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

BOT_NAME = "Hamama"
ABOUT = "הכירו את הדבר החדש האהוב עליכם!"
DESCRIPTION = (
    "מחפשים את המשחק הבא שלכם? Hamama ממליצה לכם על משחק מתוך אוסף נבחר "
    "של משחקים מעניינים ופופולריים למכשירים ניידים, למחשב ולקונסולות. "
    "לחצו על כפתור המלצת המשחק בכל פעם שתרצו לקבל הצעה חדשה."
)

# Curated recommendations are stored locally. No external API or database is used.
GAMES = [
    {
        "title": "Stardew Valley",
        "genre": "Farming / life simulation",
        "platforms": "PC, PlayStation, Xbox, Nintendo Switch, iOS and Android",
        "about": "Build a farm, meet the locals, explore caves and shape a relaxed countryside life.",
        "url": "https://www.stardewvalley.net/",
    },
    {
        "title": "Minecraft",
        "genre": "Sandbox / survival",
        "platforms": "PC, PlayStation, Xbox, Nintendo Switch, iOS and Android",
        "about": "Explore an open world, gather resources and build almost anything you can imagine.",
        "url": "https://www.minecraft.net/",
    },
    {
        "title": "Among Us",
        "genre": "Social deduction",
        "platforms": "PC, PlayStation, Xbox, Nintendo Switch, iOS and Android",
        "about": "Work with your crew, complete tasks and figure out who is secretly sabotaging the team.",
        "url": "https://www.innersloth.com/games/among-us/",
    },
    {
        "title": "Monument Valley",
        "genre": "Puzzle / adventure",
        "platforms": "iOS and Android",
        "about": "Guide a character through beautiful impossible architecture and clever optical illusions.",
        "url": "https://www.monumentvalleygame.com/",
    },
    {
        "title": "Terraria",
        "genre": "Adventure / sandbox",
        "platforms": "PC, PlayStation, Xbox, Nintendo Switch, iOS and Android",
        "about": "Dig, craft, build and battle through a huge world full of discoveries.",
        "url": "https://terraria.org/",
    },
    {
        "title": "Portal 2",
        "genre": "Puzzle / platform",
        "platforms": "PC, PlayStation and Xbox",
        "about": "Solve inventive physics-based puzzles using a portal device in a witty sci-fi world.",
        "url": "https://store.steampowered.com/app/620/Portal_2/",
    },
    {
        "title": "Celeste",
        "genre": "Platformer",
        "platforms": "PC, PlayStation, Xbox and Nintendo Switch",
        "about": "Take on precise, challenging platforming while helping Madeline climb a mountain.",
        "url": "https://www.celestegame.com/",
    },
    {
        "title": "Mini Metro",
        "genre": "Strategy / simulation",
        "platforms": "PC, iOS, Android and Nintendo Switch",
        "about": "Design a growing city's subway map and keep its stations connected as demand rises.",
        "url": "https://dinopoloclub.com/games/mini-metro/",
    },
    {
        "title": "Alto's Odyssey",
        "genre": "Endless runner",
        "platforms": "iOS and Android",
        "about": "Sandboard across beautiful landscapes, discover hidden places and enjoy a relaxing ride.",
        "url": "https://www.altosodyssey.com/",
    },
    {
        "title": "Slay the Spire",
        "genre": "Deck-building / strategy",
        "platforms": "PC, PlayStation, Xbox, Nintendo Switch and mobile",
        "about": "Build a card deck, make tactical choices and fight your way through a changing tower.",
        "url": "https://www.megacrit.com/",
    },
    {
        "title": "Hollow Knight",
        "genre": "Action / adventure",
        "platforms": "PC, PlayStation, Xbox and Nintendo Switch",
        "about": "Explore a vast underground kingdom, uncover secrets and face challenging creatures.",
        "url": "https://www.hollowknight.com/",
    },
    {
        "title": "Subnautica",
        "genre": "Exploration / survival",
        "platforms": "PC, PlayStation, Xbox and Nintendo Switch",
        "about": "Explore an ocean planet, gather supplies and uncover what lies beneath the waves.",
        "url": "https://unknownworlds.com/subnautica/",
    },
    {
        "title": "Brawlhalla",
        "genre": "Fighting",
        "platforms": "PC, PlayStation, Xbox, Nintendo Switch, iOS and Android",
        "about": "Jump into fast platform-fighting matches with a wide roster of characters.",
        "url": "https://www.brawlhalla.com/",
    },
    {
        "title": "The Room",
        "genre": "Puzzle / mystery",
        "platforms": "iOS, Android and PC",
        "about": "Inspect intricate objects, solve tactile puzzles and uncover a mysterious story.",
        "url": "https://www.fireproofgames.com/",
    },
    {
        "title": "Rocket League",
        "genre": "Sports / driving",
        "platforms": "PC, PlayStation, Xbox and Nintendo Switch",
        "about": "Play high-energy football matches with rocket-powered cars.",
        "url": "https://www.rocketleague.com/",
    },
    {
        "title": "Chess",
        "genre": "Board / strategy",
        "platforms": "Web, iOS and Android",
        "about": "Play the timeless strategy game, practise your skills and challenge other players.",
        "url": "https://www.chess.com/",
    },
]

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🎮 המלץ על משחק", callback_data="recommend")]]
    )


def format_recommendation(game: dict) -> str:
    return (
        "🎮 <b>Your game recommendation</b>\n\n"
        f"<b>{game['title']}</b>\n"
        f"🎯 <b>Genre:</b> {game['genre']}\n"
        f"🖥 <b>Platforms:</b> {game['platforms']}\n\n"
        f"{game['about']}\n\n"
        f"🔗 <a href=\"{game['url']}\">View game</a>\n\n"
        "Want another suggestion? Tap the button below."
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome = (
        "אם הגעתם לכאן תהיו בטוחים שהגעתם לתחנה האחרונה שלכם לעולמי עולמים ❤️‍🔥\n\n"
        "תכירו את הקבוע החדש שלכם 💚!\n\n"
        "5G מתנה בקנייה ראשונית\n\n"
        "להזמנות ומענה לחצו 👇\n\n"
        "https://t.me/hamama1283\n\n"
        "https://t.me/hamama1283\n\n"
        "https://t.me/hamama1283"
    )
    image_path = os.path.join(os.path.dirname(__file__), "bb927326-accc-43da-9d0e-f7f2db8b9f5b.jpeg")
    with open(image_path, "rb") as photo:
        await update.effective_message.reply_photo(
            photo=photo,
            caption=welcome,
            reply_markup=main_keyboard(),
        )


async def recommend(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    previous_title = context.user_data.get("last_recommendation")
    choices = [game for game in GAMES if game["title"] != previous_title]
    game = random.choice(choices or GAMES)
    context.user_data["last_recommendation"] = game["title"]

    await query.message.reply_text(
        format_recommendation(game),
        reply_markup=main_keyboard(),
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


async def post_init(application: Application) -> None:
    # Publish the bot's About and Description in Telegram's bot profile.
    await application.bot.set_my_short_description(short_description=ABOUT)
    await application.bot.set_my_description(description=DESCRIPTION)


def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN environment variable is missing.")

    application = (
        Application.builder()
        .token(token)
        .post_init(post_init)
        .build()
    )
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(recommend, pattern="^recommend$"))

    logger.info("%s is starting...", BOT_NAME)
    application.run_polling()


if __name__ == "__main__":
    main()
