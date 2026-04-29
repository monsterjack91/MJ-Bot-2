
# ======================
#𝙈𝙞𝙭 𝙉𝙪𝙢𝙗𝙚𝙧𝙨 ➤ 𝙉𝙤 𝘿𝙪𝙥𝙡𝙞𝙘𝙖𝙩𝙚𝙨 🚫MJ🚩
# ======================
def shuffle_numbers(numbers):
    try:
        random.shuffle(numbers)
    except:
        pass
    return numbers

import time
import requests
import json
import re
import os
from datetime import datetime, date, timedelta
from pathlib import Path
import sqlite3
import telebot
from telebot import types
import threading
import random
import traceback

# ======================
# 🔐 𝘼𝙋𝙄 𝘽𝙖𝙨𝙚 𝘾𝙤𝙣𝙛𝙞𝙜 ⚙️
# ======================
API_PANELS = [
    {
        "url": "http://147.135.212.197/crapi/time/viewstats",
        "token": "SE9RNEVBYUhIaJN3YpVSikeYbFpzimaGhGRqeWKFhlxkU2JpXYA="
    },
    {
        "url": "http://147.135.212.197/crapi/time/viewstats",  # ضع رابط اللوحة الثانية هنا
        "token": "SE9XNEVBlWGIbYpzVVFwZoVOVUmBjJBhR4xvZFaVin5EjZRafl8=" # ضع توكن اللوحة الثانية هنا
    }
]

# سيتم استخدام أول لوحة افتراضياً إذا لم يتم تعديل الكود في الأسفل
API_URL = API_PANELS[0]["url"]
API_TOKEN = API_PANELS[0]["token"]


# ======================
# 🔗 إعدادات الروابط والقنوات
# ======================
CHANNEL_1_URL = "https://t.me/mjnumberchannelofficial"
CHANNEL_2_URL = "https://t.me/mjotpgroup"
OWNER_1_LINK = "t.me/Beginner_jack"
OWNER_2_LINK = "t.me/Beginner_jack"

# ======================
# 🤖 إعدادات البوت
# ======================
BOT_TOKEN = "8712457333:AAEpsdo4hnjBOxdOwTh-wY8BRZ6jWfjo1eM"
CHAT_IDS = ["-1003898262328"]
REFRESH_INTERVAL = 2
ADMIN_IDS = [6962866253]
OWNER_ID = 6962866253
DB_PATH = "data.db"

# ======================
# 🗺️ أكواد الدول المحدثة
# ======================
COUNTRY_CODES = {
    "1": ("USA/Canada", "🇺🇸"),
    "7": ("Kazakhstan", "🇰🇿"),
    "20": ("Egypt", "🇪🇬"),
    "27": ("South Africa", "🇿🇦"),
    "30": ("Greece", "🇬🇷"),
    "31": ("Netherlands", "🇳🇱"),
    "32": ("Belgium", "🇧🇪"),
    "33": ("France", "🇫🇷"),
    "34": ("Spain", "🇪🇸"),
    "36": ("Hungary", "🇭🇺"),
    "39": ("Italy", "🇮🇹"),
    "40": ("Romania", "🇷🇴"),
    "41": ("Switzerland", "🇨🇭"),
    "43": ("Austria", "🇦🇹"),
    "44": ("UK", "🇬🇧"),
    "45": ("Denmark", "🇩🇰"),
    "46": ("Sweden", "🇸🇪"),
    "47": ("Norway", "🇳🇴"),
    "48": ("Poland", "🇵🇱"),
    "49": ("Germany", "🇩🇪"),
    "51": ("Peru", "🇵🇪"),
    "52": ("Mexico", "🇲🇽"),
    "53": ("Cuba", "🇨🇺"),
    "54": ("Argentina", "🇦🇷"),
    "55": ("Brazil", "🇧🇷"),
    "56": ("Chile", "🇨🇱"),
    "57": ("Colombia", "🇨🇴"),
    "58": ("Venezuela", "🇻🇪"),
    "60": ("Malaysia", "🇲🇾"),
    "61": ("Australia", "🇦🇺"),
    "62": ("Indonesia", "🇮🇩"),
    "63": ("Philippines", "🇵🇭"),
    "64": ("New Zealand", "🇳🇿"),
    "65": ("Singapore", "🇸🇬"),
    "66": ("Thailand", "🇹🇭"),
    "81": ("Japan", "🇯🇵"),
    "82": ("South Korea", "🇰🇷"),
    "84": ("Vietnam", "🇻🇳"),
    "86": ("China", "🇨🇳"),
    "90": ("Turkey", "🇹🇷"),
    "91": ("India", "🇮🇳"),
    "92": ("Pakistan", "🇵🇰"),
    "93": ("Afghanistan", "🇦🇫"),
    "94": ("Sri Lanka", "🇱🇰"),
    "95": ("Myanmar", "🇲🇲"),
    "98": ("Iran", "🇮🇷"),
    "211": ("South Sudan", "🇸🇸"),
    "212": ("Morocco", "🇲🇦"),
    "213": ("Algeria", "🇩🇿"),
    "216": ("Tunisia", "🇹🇳"),
    "218": ("Libya", "🇱🇾"),
    "220": ("Gambia", "🇬🇲"),
    "221": ("Senegal", "🇸🇳"),
    "222": ("Mauritania", "🇲🇷"),
    "223": ("Mali", "🇲🇱"),
    "224": ("Guinea", "🇬🇳"),
    "225": ("Ivory Coast", "🇨🇮"),
    "226": ("Burkina Faso", "🇧🇫"),
    "227": ("Niger", "🇳🇪"),
    "228": ("Togo", "🇹🇬"),
    "229": ("Benin", "🇧🇯"),
    "230": ("Mauritius", "🇲🇺"),
    "231": ("Liberia", "🇱🇷"),
    "232": ("Sierra Leone", "🇸🇱"),
    "233": ("Ghana", "🇬🇭"),
    "234": ("Nigeria", "🇳🇬"),
    "235": ("Chad", "🇹🇩"),
    "236": ("Central African Republic", "🇨🇫"),
    "237": ("Cameroon", "🇨🇲"),
    "238": ("Cape Verde", "🇨🇻"),
    "239": ("Sao Tome", "🇸🇹"),
    "240": ("Equatorial Guinea", "🇬🇶"),
    "241": ("Gabon", "🇬🇦"),
    "242": ("Congo", "🇨🇬"),
    "243": ("DR Congo", "🇨🇩"),
    "244": ("Angola", "🇦🇴"),
    "245": ("Guinea-Bissau", "🇬🇼"),
    "248": ("Seychelles", "🇸🇨"),
    "249": ("Sudan", "🇸🇩"),
    "250": ("Rwanda", "🇷🇼"),
    "251": ("Ethiopia", "🇪🇹"),
    "252": ("Somalia", "🇸🇴"),
    "253": ("Djibouti", "🇩🇯"),
    "254": ("Kenya", "🇰🇪"),
    "255": ("Tanzania", "🇹🇿"),
    "256": ("Uganda", "🇺🇬"),
    "257": ("Burundi", "🇧🇮"),
    "258": ("Mozambique", "🇲🇿"),
    "260": ("Zambia", "🇿🇲"),
    "261": ("Madagascar", "🇲🇬"),
    "262": ("Reunion", "🇷🇪"),
    "263": ("Zimbabwe", "🇿🇼"),
    "264": ("Namibia", "🇳🇦"),
    "265": ("Malawi", "🇲🇼"),
    "266": ("Lesotho", "🇱🇸"),
    "267": ("Botswana", "🇧🇼"),
    "268": ("Eswatini", "🇸🇿"),
    "269": ("Comoros", "🇰🇲"),
    "350": ("Gibraltar", "🇬🇮"),
    "351": ("Portugal", "🇵🇹"),
    "352": ("Luxembourg", "🇱🇺"),
    "353": ("Ireland", "🇮🇪"),
    "354": ("Iceland", "🇮🇸"),
    "355": ("Albania", "🇦🇱"),
    "356": ("Malta", "🇲🇹"),
    "357": ("Cyprus", "🇨🇾"),
    "358": ("Finland", "🇫🇮"),
    "359": ("Bulgaria", "🇧🇬"),
    "370": ("Lithuania", "🇱🇹"),
    "371": ("Latvia", "🇱🇻"),
    "372": ("Estonia", "🇪🇪"),
    "373": ("Moldova", "🇲🇩"),
    "374": ("Armenia", "🇦🇲"),
    "375": ("Belarus", "🇧🇾"),
    "376": ("Andorra", "🇦🇩"),
    "377": ("Monaco", "🇲🇨"),
    "378": ("San Marino", "🇸🇲"),
    "380": ("Ukraine", "🇺🇦"),
    "381": ("Serbia", "🇷🇸"),
    "382": ("Montenegro", "🇲🇪"),
    "383": ("Kosovo", "🇽🇰"),
    "385": ("Croatia", "🇭🇷"),
    "386": ("Slovenia", "🇸🇮"),
    "387": ("Bosnia", "🇧🇦"),
    "389": ("North Macedonia", "🇲🇰"),
    "420": ("Czech Republic", "🇨🇿"),
    "421": ("Slovakia", "🇸🇰"),
    "423": ("Liechtenstein", "🇱🇮"),
    "500": ("Falkland Islands", "🇫🇰"),
    "501": ("Belize", "🇧🇿"),
    "502": ("Guatemala", "🇬🇹"),
    "503": ("El Salvador", "🇸🇻"),
    "504": ("Honduras", "🇭🇳"),
    "505": ("Nicaragua", "🇳🇮"),
    "506": ("Costa Rica", "🇨🇷"),
    "507": ("Panama", "🇵🇦"),
    "509": ("Haiti", "🇭🇹"),
    "591": ("Bolivia", "🇧🇴"),
    "592": ("Guyana", "🇬🇾"),
    "593": ("Ecuador", "🇪🇨"),
    "595": ("Paraguay", "🇵🇾"),
    "597": ("Suriname", "🇸🇷"),
    "598": ("Uruguay", "🇺🇾"),
    "670": ("Timor-Leste", "🇹🇱"),
    "673": ("Brunei", "🇧🇳"),
    "674": ("Nauru", "🇳🇷"),
    "675": ("Papua New Guinea", "🇵🇬"),
    "676": ("Tonga", "🇹🇴"),
    "677": ("Solomon Islands", "🇸🇧"),
    "678": ("Vanuatu", "🇻🇺"),
    "679": ("Fiji", "🇫🇯"),
    "680": ("Palau", "🇵🇼"),
    "685": ("Samoa", "🇼🇸"),
    "686": ("Kiribati", "🇰🇮"),
    "687": ("New Caledonia", "🇳🇨"),
    "688": ("Tuvalu", "🇹🇻"),
    "689": ("French Polynesia", "🇵🇫"),
    "691": ("Micronesia", "🇫🇲"),
    "692": ("Marshall Islands", "🇲🇭"),
    "850": ("North Korea", "🇰🇵"),
    "852": ("Hong Kong", "🇭🇰"),
    "853": ("Macau", "🇲🇴"),
    "855": ("Cambodia", "🇰🇭"),
    "856": ("Laos", "🇱🇦"),
    "960": ("Maldives", "🇲🇻"),
    "961": ("Lebanon", "🇱🇧"),
    "962": ("Jordan", "🇯🇴"),
    "963": ("Syria", "🇸🇾"),
    "964": ("Iraq", "🇮🇶"),
    "965": ("Kuwait", "🇰🇼"),
    "966": ("Saudi Arabia", "🇸🇦"),
    "967": ("Yemen", "🇾🇪"),
    "968": ("Oman", "🇴🇲"),
    "970": ("Palestine", "🇵🇸"),
    "971": ("UAE", "🇦🇪"),
    "972": ("Israel", "🇮🇱"),
    "973": ("Bahrain", "🇧🇭"),
    "974": ("Qatar", "🇶🇦"),
    "975": ("Bhutan", "🇧🇹"),
    "976": ("Mongolia", "🇲🇳"),
    "977": ("Nepal", "🇳🇵"),
    "992": ("Tajikistan", "🇹🇯"),
    "993": ("Turkmenistan", "🇹🇲"),
    "994": ("Azerbaijan", "🇦🇿"),
    "995": ("Georgia", "🇬🇪"),
    "996": ("Kyrgyzstan", "🇰🇬"),
    "998": ("Uzbekistan", "🇺🇿"),
}

# ======================
# 📦 متغيرات مؤقتة
# ======================
temp_combos = {}
user_states = {}

class CRAPI:
    """فئة للتعامل مع CR API"""
    
    def __init__(self):
        self.api_url = API_URL
        self.api_token = API_TOKEN
        
    def fetch_messages(self, records=100, hours_back=1):
        """جلب الرسائل من جميع لوحات API"""
        all_messages = []
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(hours=hours_back)

            dt1 = start_time.strftime("%Y-%m-%d %H:%M:%S")
            dt2 = end_time.strftime("%Y-%m-%d %H:%M:%S")

            for panel in API_PANELS:
                try:
                    params = {
                        'token': panel["token"],
                        'dt1': dt1,
                        'dt2': dt2,
                        'records': records
                    }

                    response = requests.get(panel["url"], params=params, timeout=30)

                    if response.status_code == 200:
                        data = response.json()
                        if data.get('status') == 'success':
                            all_messages.extend(data.get('data', []))

                except Exception as e:
                    print(f"[API] ❌ Error in panel: {panel['url']} | {e} ⚠️")

            return all_messages

        except Exception as e:
            print(f"[API] ❌ 𝙂𝙀𝙉𝙀𝙍𝘼𝙇 𝙁𝙀𝙏𝘾𝙃 𝙀𝙍𝙍𝙊𝙍 → {e}")
            return []
            
        except Exception as e:
            print(f"[API] ❌ 𝙁𝙀𝙏𝘾𝙃 𝙀𝙍𝙍𝙊𝙍 → {e}")
            return []
    
    def check_token_valid(self):
        """التحقق من صحة التوكن"""
        try:
            params = {'token': self.api_token, 'records': 1}
            response = requests.get(self.api_url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return data.get('status') != 'error'
            return False
        except:
            return False

crapi = CRAPI()

# ======================
# 🗄️ دوال قاعدة البيانات
# ======================
def init_db():
    os.makedirs('/storage/emulated/0/app', exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            last_name TEXT,
            country_code TEXT,
            assigned_number TEXT,
            is_banned INTEGER DEFAULT 0,
            private_combo_country TEXT DEFAULT NULL
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS combos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            country_code TEXT UNIQUE,
            custom_name TEXT,
            numbers TEXT
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS otp_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dt TEXT,
            num TEXT,
            cli TEXT,
            message TEXT,
            otp TEXT,
            country TEXT,
            service TEXT,
            sent_to_user INTEGER,
            sent_to_group INTEGER,
            timestamp TEXT
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS bot_settings (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    ''')
    
    settings = [
        ('channel_1', CHANNEL_1_URL),
        ('channel_2', CHANNEL_2_URL),
        ('owner_1', OWNER_1_LINK),
        ('owner_2', OWNER_2_LINK)
    ]
    
    for key, value in settings:
        c.execute("INSERT OR IGNORE INTO bot_settings (key, value) VALUES (?, ?)", (key, value))

    # تأكد من وجود عمود اسم الرينج
    try:
        c.execute("ALTER TABLE combos ADD COLUMN custom_name TEXT")
    except:
        pass

    conn.commit()
    conn.close()

init_db()

def get_setting(key):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT value FROM bot_settings WHERE key=?", (key,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else ""

def set_setting(key, value):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("REPLACE INTO bot_settings (key, value) VALUES (?, ?)", (key, value))
    conn.commit()
    conn.close()

def get_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    return row

def save_user(user_id, username="", first_name="", last_name="", country_code=None, assigned_number=None, private_combo_country=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    existing_data = get_user(user_id)
    if existing_data:
        if country_code is None:
            country_code = existing_data[4]
        if assigned_number is None:
            assigned_number = existing_data[5]
        if private_combo_country is None:
            private_combo_country = existing_data[7]

    c.execute("""
        REPLACE INTO users (user_id, username, first_name, last_name, country_code, assigned_number, is_banned, private_combo_country)
        VALUES (?, ?, ?, ?, ?, ?, COALESCE((SELECT is_banned FROM users WHERE user_id=?), 0), ?)
    """, (
        user_id,
        username,
        first_name,
        last_name,
        country_code,
        assigned_number,
        user_id,
        private_combo_country
    ))
    conn.commit()
    conn.close()


def get_combo_name(country_code):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("SELECT custom_name FROM combos WHERE country_code=?", (country_code,))
        row = c.fetchone()
    except:
        row = None
    conn.close()

    if row and row[0]:
        return row[0]

    if country_code in COUNTRY_CODES:
        return COUNTRY_CODES[country_code][0]

    return "Unknown"


def get_all_combos():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT country_code FROM combos")
    combos = [row[0] for row in c.fetchall()]
    conn.close()
    return combos

def assign_number_to_user(user_id, number):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET assigned_number=? WHERE user_id=?", (number, user_id))
    conn.commit()
    conn.close()

def get_user_by_number(number):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT user_id FROM users WHERE assigned_number=?", (number,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def release_number(old_number):
    if not old_number:
        return
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET assigned_number=NULL WHERE assigned_number=?", (old_number,))
    conn.commit()
    conn.close()

def get_combo(country_code, user_id=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT numbers FROM combos WHERE country_code=?", (country_code,))
    row = c.fetchone()
    conn.close()
    return json.loads(row[0]) if row else []


def save_combo(country_code, numbers, custom_name=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    if not custom_name and country_code in COUNTRY_CODES:
        custom_name = COUNTRY_CODES[country_code][0]

    c.execute("REPLACE INTO combos (country_code, custom_name, numbers) VALUES (?, ?, ?)",
              (country_code, custom_name, json.dumps(numbers)))
    conn.commit()
    conn.close()


def delete_combo(country_code):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM combos WHERE country_code=?", (country_code,))
    conn.commit()
    conn.close()

def get_available_numbers(country_code, user_id=None):
    all_numbers = get_combo(country_code, user_id)
    if not all_numbers:
        return []
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT assigned_number FROM users WHERE assigned_number IS NOT NULL AND assigned_number != ''")
    used_numbers = set(row[0] for row in c.fetchall())
    conn.close()
    available = [num for num in all_numbers if num not in used_numbers]
    return available

def log_otp_to_db(dt, num, cli, message, otp, country, service, sent_to_user=0, sent_to_group=0):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO otp_logs (dt, num, cli, message, otp, country, service, sent_to_user, sent_to_group, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (dt, num, cli, message, otp, country, service, sent_to_user, sent_to_group, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def is_otp_already_sent(message):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT 1 FROM otp_logs WHERE message=? LIMIT 1", (message,))
    exists = c.fetchone() is not None
    conn.close()
    return exists

def get_all_users():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT user_id FROM users WHERE is_banned=0")
    users = [row[0] for row in c.fetchall()]
    conn.close()
    return users

def ban_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET is_banned=1 WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()

def unban_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET is_banned=0 WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()

def get_otp_logs(limit=50):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM otp_logs ORDER BY id DESC LIMIT ?", (limit,))
    logs = c.fetchall()
    conn.close()
    return logs

# ======================
# 🤖 إنشاء بوت Telegram
# ======================
bot = telebot.TeleBot(BOT_TOKEN)

# ======================
# 🔒 الاشتراك الإجباري
# ======================
FORCE_SUB_CHANNELS = [
    CHANNEL_1_URL,
    CHANNEL_2_URL
]

OTP_GROUP_LINK = "https://t.me/mjotpgroup"

def is_force_sub_enabled():
    val = get_setting("force_sub")
    return val != "off"

def check_user_joined(user_id):
    try:
        for ch in FORCE_SUB_CHANNELS:
            username = ch.split("/")[-1]
            member = bot.get_chat_member(f"@{username}", user_id)
            if member.status not in ["member","administrator","creator"]:
                return False
        return True
    except:
        return False

def send_force_sub(message):
    markup = types.InlineKeyboardMarkup()
    for ch in FORCE_SUB_CHANNELS:
        markup.add(types.InlineKeyboardButton("📢 Join Channel", url=ch))
    markup.add(types.InlineKeyboardButton("✅ Confirm", callback_data="check_sub"))
    
    bot.send_message(
        message.chat.id,
        "🔒 𝙎𝙐𝘽𝙎𝘾𝙍𝙄𝘽𝙀 𝙁𝙄𝙍𝙎𝙏 → 𝙏𝙃𝙀𝙉 𝘾𝙊𝙉𝙁𝙄𝙍𝙈",
        reply_markup=markup
    )


# ======================
# 🎯 دوال المساعدة
# ======================
def is_admin(user_id):
    return user_id in ADMIN_IDS or user_id == OWNER_ID

def is_owner(user_id):
    return user_id == OWNER_ID

def is_banned(user_id):
    user = get_user(user_id)
    return user and user[6] == 1

def extract_otp_from_message(message):
    if not message:
        return "N/A"
    
    patterns = [
        r'(?:code|رمز|كود|verification|تحقق|otp|pin)[:\s\-]*[‎]?(\d{3,8})',
        r'(\d{3,4})[\s\-]?(\d{3,4})',
        r'\b(\d{4,6})\b',
        r'(\d{3})-(\d{3})',  # للشكل 123-456
        r'whatsapp.*?(\d{3,6})',  # لرسائل واتساب
    ]
    
    message_clean = message.lower()
    
    for pattern in patterns:
        matches = re.findall(pattern, message_clean, re.IGNORECASE)
        if matches:
            if isinstance(matches[0], tuple):
                combined = ''.join(str(x) for x in matches[0])
                return combined.zfill(6)
            return str(matches[0]).zfill(6)
    
    numbers = re.findall(r'\b\d{4,6}\b', message)
    return numbers[0] if numbers else "N/A"

def detect_service_from_cli(cli, message):
    cli_lower = (cli or "").lower()
    msg_lower = message.lower()
    
    services = {
        "whatsapp": ["whatsapp", "واتساب"],
        "facebook": ["facebook", "فيسبوك", "fb"],
        "instagram": ["instagram", "انستقرام"],
        "telegram": ["telegram", "تيليجرام"],
        "google": ["google", "جوجل"],
        "twitter": ["twitter", "تويتر"],
        "tiktok": ["tiktok", "تيك توك"],
        "snapchat": ["snapchat", "سناب"],
        "amazon": ["amazon", "امازون"],
        "paypal": ["paypal", "باي بال"],
        "microsoft": ["microsoft", "مايكروسوفت"],
        "apple": ["apple", "ابل"],
        "netflix": ["netflix", "نتفليكس"],
        "spotify": ["spotify", "سبوتيفاي"],
        "discord": ["discord", "ديسكورد"],
        "uber": ["uber", "اوبر"],
    }
    
    for service, keywords in services.items():
        for keyword in keywords:
            if keyword in cli_lower or keyword in msg_lower:
                return service.upper()
    
    return cli.upper() if cli else "GENERAL"

def get_country_from_number(num):
    if not num:
        return "Unknown", "🌍"
    
    clean_num = re.sub(r'\D', '', str(num))
    
    for code, (name, flag) in COUNTRY_CODES.items():
        if clean_num.startswith(code):
            return name, flag
    
    return "Unknown", "🌍"

def html_escape(text):
    """هروب أحرف HTML (من MAFYA.py)"""
    if not text:
        return ""
    return (str(text)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;"))

def mask_number(number):
    """إخفاء الرقم (من BODY.py)"""
    if not number or number == "N/A":
        return "N/A"
    
    number = str(number).strip()
    if len(number) > 8:
        return number[:7] + "••" + number[-4:]
    return number

# ======================
# 📨 دوال الإرسال - نسخة BODY.py المحدثة
# ======================
def format_otp_message_new(msg_data):
    """تنسيق الرسالة بنفس شكل BODY.py"""
    dt = msg_data.get('dt', 'N/A')
    num = msg_data.get('num', 'N/A')
    cli = msg_data.get('cli', 'N/A')
    message = msg_data.get('message', 'N/A')
    
    otp = extract_otp_from_message(message)
    service = detect_service_from_cli(cli, message)
    country_name, country_flag = get_country_from_number(num)
    
    try:
        dt_obj = datetime.strptime(dt, "%Y-%m-%d %H:%M:%S")
        formatted_time = dt_obj.strftime("%Y-%m-%d %H:%M:%S")
    except:
        formatted_time = dt
    
    masked_num = mask_number(num)
    
    if otp != "N/A":
        otp_display = otp
    else:
        otp_display = "N/A"
    
    # التنسيق الجديد المشابه لـ BODY.py
    message_html = f"""<blockquote>{country_flag} <b>{country_name} {service} RECEIVED!</b> ✨</blockquote>
<blockquote>⏰ <b>Time:</b> {formatted_time}</blockquote>
<blockquote>🌍 <b>Country:</b> {country_name} {country_flag}</blockquote>
<blockquote>⚙️ <b>Service:</b> {service}</blockquote>
<blockquote>📞 <b>Number:</b> {masked_num}</blockquote>
<blockquote>🔑 <b>OTP:</b> {otp_display}</blockquote>
<blockquote>📩 <b>Full Message:</b>
{html_escape(message)}</blockquote>"""
    
    return message_html, otp, country_name, service

def send_to_telegram_group_new(text):
    """إرسال للجروب بنفس شكل BODY.py"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    
    keyboard = {
        "inline_keyboard": [
            [
                {"text": "Owner ~", "url": "t.me/Beginner_jack"},
                {"text": "Channel", "url": get_setting('https://t.me/mjotpgroup')}
            ],
            [
                {"text": "Owner 2", "url": "t.me/Beginner_jack"},
                {"text": "Channel 2", "url": get_setting('https://t.me/mjnumberchannelofficial')}
            ]
        ]
    }
    
    success = 0
    for chat_id in CHAT_IDS:
        try:
            payload = {
                "chat_id": chat_id,
                "text": text,
                "parse_mode": "HTML",
                "reply_markup": json.dumps(keyboard)
            }
            resp = requests.post(url, data=payload, timeout=10)
            if resp.status_code == 200:
                success += 1
        except Exception as e:
            print(f"[!] خطأ Telegram لـ {chat_id}: {e}")
    
    return success > 0

def process_and_send_message_new(msg_data):
    """معالجة الرسائل بالشكل الجديد"""
    try:
        formatted_msg, otp, country, service = format_otp_message_new(msg_data)
        
        if is_otp_already_sent(msg_data.get('message', '')):
            print(f"[API] ⏭️ 𝗗𝗨𝗣𝗟𝗜𝗖𝗔𝗧𝗘 𝗠𝗘𝗦𝗦𝗔𝗚𝗘 𝗦𝗞𝗜𝗣𝗣𝗘𝗗⚡")
            return False
        
        group_sent = send_to_telegram_group_new(formatted_msg)
        
        num = msg_data.get('num', '')
        user_id = get_user_by_number(num)
        user_sent = 0
        
        if user_id:
            try:
                user_msg = f"""📱 Your OTP Code 🦂, ~ من {service}:
🔑 <code>{otp}</code>
📞 الرقم: <code>{num}</code>
🌍 الدولة: {country}"""
                
                markup = types.InlineKeyboardMarkup()
                markup.row(
                    types.InlineKeyboardButton("Owner ~", url="t.me/Beginner_jack"),
                    types.InlineKeyboardButton("Channel", url=get_setting('channel_1'))
                )
                
                bot.send_message(
                    user_id, 
                    user_msg,
                    reply_markup=markup, 
                    parse_mode="HTML"
                )
                user_sent = 1
            except Exception as e:
                print(f"[!] 𝙊𝙏𝙋 𝘼𝙏𝙏𝙀𝙈𝙋𝙏 𝘽𝙇𝙊𝘾𝙆𝙀𝘿 ➤ 𝙐𝙎𝙀𝙍 {user_id} ❌ 𝙍𝙀𝘼𝙎𝙊𝙉: {e}")
        
        log_otp_to_db(
            dt=msg_data.get('dt'),
            num=num,
            cli=msg_data.get('cli', ''),
            message=msg_data.get('message', ''),
            otp=otp,
            country=country,
            service=service,
            sent_to_user=user_sent,
            sent_to_group=1 if group_sent else 0
        )
        
        print(f"[API] ✅ 𝗢𝗧𝗣 𝗦𝗘𝗡𝗧 𝗦𝗨𝗖𝗖𝗘𝗦𝗦𝗙𝗨𝗟𝗟𝗬 ⚡: {country} | {otp} | {service}")
        return True
        
    except Exception as e:
        print(f"[API] ❌ 𝗦𝗬𝗦𝗧𝗘𝗠 𝗘𝗥𝗥𝗢𝗥 ⚠️أ: {e}")
        traceback.print_exc()
        return False

# ======================
# 🎮 أوامر البوت
# ======================

@bot.message_handler(commands=['start'])

def send_welcome(message):

    if is_force_sub_enabled() and not check_user_joined(message.from_user.id):
        send_force_sub(message)
        return

    if is_banned(message.from_user.id):
        bot.reply_to(message, """
🚫 𝗕𝗔𝗡 𝗗𝗘𝗧𝗘𝗖𝗧𝗘𝗗 ⚠️

👑 𝗠𝗢𝗡𝗦𝗧𝗘𝗥 𝗝𝗔𝗖𝗞 𝗦𝗬𝗦𝗧𝗘𝗠
⚡ 𝗝𝗔𝗖𝗞 ∞ 𝗕𝗥𝗔𝗡𝗗 𝗦𝗘𝗖𝗨𝗥𝗜𝗧𝗬

🔒 𝗬𝗢𝗨 𝗔𝗥𝗘 𝗕𝗔𝗡𝗡𝗘𝗗
⛔ 𝗔𝗖𝗖𝗘𝗦𝗦 𝗗𝗘𝗡𝗜𝗘𝗗
""")
        return
    
    if not get_user(message.from_user.id):
        for admin in ADMIN_IDS:
            try:
                caption = f"""
🆕 𝙉𝙀𝙒 𝙀𝙉𝙏𝙍𝙔 𝘿𝙀𝙏𝙀𝘾𝙏𝙀𝘿 ⚠️

👑 𝙈𝙊𝙉𝙎𝙏𝙀𝙍 𝙅𝘼𝘾𝙆 𝙏𝙍𝘼𝘾𝙆𝙄𝙉𝙂 𝙎𝙔𝙎𝙏𝙀𝙈
━━━━━━━━━━━━━━━━━━

🆔 𝙄𝘿: {message.from_user.id}
👤 𝙐𝙎𝙀𝙍: @{message.from_user.username or 'None'}
📛 𝙄𝘿𝙀𝙉𝙏𝙄𝙏𝙔: {message.from_user.first_name or ''} {message.from_user.last_name or ''}

⚡ 𝙇𝙊𝙂 𝙎𝙏𝘼𝙏𝙐𝙎 ➤ 𝙎𝘼𝙑𝙀𝘿
"""
                bot.send_message(admin, caption, parse_mode="Markdown")
            except:
                pass
    
    save_user(
        message.from_user.id,
        username=message.from_user.username or "",
        first_name=message.from_user.first_name or "",
        last_name=message.from_user.last_name or ""
    )
    
    countries = get_all_combos()
    
    if not countries:
        markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            "➕ 𝗔𝗗𝗗 𝗖𝗢𝗠𝗕𝗢 ⚡ 𝗔𝗗𝗠𝗜𝗡",
            callback_data="admin_add_combo"
        )
    )

    bot.send_message(
        message.chat.id,
        """
⚠️ 𝗦𝗬𝗦𝗧𝗘𝗠 𝗡𝗢𝗧𝗜𝗖𝗘

🌍 No countries are available at the moment.
👑 Please contact system administrators.

━━━━━━━━━━━━━━━━━━
⚡ 𝗠𝗢𝗡𝗦𝗧𝗘𝗥 𝗝𝗔𝗖𝗞 𝗖𝗢𝗡𝗧𝗥𝗢𝗟 𝗣𝗔𝗡𝗘𝗟
        """,
        reply_markup=markup
    )
    return
    
    markup = types.InlineKeyboardMarkup()
    
    for code in countries:
        if code in COUNTRY_CODES:
            name = get_combo_name(code)
            flag = COUNTRY_CODES.get(code,("","🌍"))[1]
            button_text = f"{flag} {name}"
            markup.add(types.InlineKeyboardButton(button_text, callback_data=f"country_{code}"))
    
    if is_admin(message.from_user.id):
        markup.add(types.InlineKeyboardButton("🔐 Admin Panel", callback_data="admin_panel"))
    
    bot.send_message(
        message.chat.id,
        "🌍 **Choose Your Country** 👇",
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("country_"))
def handle_country_selection(call):
    if is_banned(call.from_user.id):
        bot.answer_callback_query(call.id, "🚫 You are banned.", show_alert=True)
        return
    
    country_code = call.data.split("_", 1)[1]
    country_name, flag = COUNTRY_CODES.get(country_code, ("Unknown", "🌍"))
    
    available_numbers = get_available_numbers(country_code)
    
    if not available_numbers:
        bot.answer_callback_query(call.id, "❌ All numbers are currently in use.", show_alert=True)
        return
    
    selected_number = random.choice(available_numbers)
    
    user_data = get_user(call.from_user.id)
    if user_data and user_data[5]:
        release_number(user_data[5])
    
    assign_number_to_user(call.from_user.id, selected_number)
    save_user(call.from_user.id, country_code=country_code, assigned_number=selected_number)
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("👥 OTP GROUP", url=OTP_GROUP_LINK))
    markup.add(types.InlineKeyboardButton("🔄 Change Number", callback_data=f"change_num_{country_code}"))
    markup.add(types.InlineKeyboardButton("🌍 Change Country", callback_data="back_to_countries"))
    
    message_text = f"""
📱 **Number:** `{selected_number}`
🌍 **Country:** {flag} {country_name}
⏳ **Waiting For OTP...**
    """
    
    bot.edit_message_text(
        message_text,
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("change_num_"))
def change_number(call):
    if is_banned(call.from_user.id):
        return
    
    country_code = call.data.split("_", 2)[2]
    country_name, flag = COUNTRY_CODES.get(country_code, ("Unknown", "🌍"))
    
    available_numbers = get_available_numbers(country_code)
    
    if not available_numbers:
        bot.answer_callback_query(call.id, "❌ All numbers are currently in use.", show_alert=True)
        return
    
    user_data = get_user(call.from_user.id)
    if user_data and user_data[5]:
        release_number(user_data[5])
    
    selected_number = random.choice(available_numbers)
    assign_number_to_user(call.from_user.id, selected_number)
    save_user(call.from_user.id, assigned_number=selected_number)
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("👥 OTP GROUP", url=OTP_GROUP_LINK))
    markup.add(types.InlineKeyboardButton("🔄 Change Number", callback_data=f"change_num_{country_code}"))
    markup.add(types.InlineKeyboardButton("🌍 Change Country", callback_data="back_to_countries"))
    
    message_text = f"""
📱 **Number:** `{selected_number}`
🌍 **Country:** {flag} {country_name}
⏳ **Waiting For OTP...**
    """
    
    bot.edit_message_text(
        message_text,
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data == "back_to_countries")
def back_to_countries(call):
    countries = get_all_combos()
    
    if not countries:
        bot.answer_callback_query(call.id, "❌ No countries available.", show_alert=True)
        return
    
    markup = types.InlineKeyboardMarkup()
    
    for code in countries:
        if code in COUNTRY_CODES:
            name = get_combo_name(code)
            flag = COUNTRY_CODES.get(code,("","🌍"))[1]
            button_text = f"{flag} {name}"
            markup.add(types.InlineKeyboardButton(button_text, callback_data=f"country_{code}"))
    
    if is_admin(call.from_user.id):
        markup.add(types.InlineKeyboardButton("🔐 Admin Panel", callback_data="admin_panel"))
    
    bot.edit_message_text(
        "🌍 **Choose Your Country** 👇",
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )


@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def check_subscription(call):
    if check_user_joined(call.from_user.id):
        try:
            bot.delete_message(call.message.chat.id, call.message.message_id)
        except:
            pass

        bot.answer_callback_query(call.id, "✅ 𝗦𝗨𝗕𝗦𝗖𝗥𝗜𝗣𝗧𝗜𝗢𝗡 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗 ⚡")
        send_welcome(call.message)

    else:
        bot.answer_callback_query(
            call.id,
            "❌ 𝗔𝗖𝗖𝗘𝗦𝗦 𝗗𝗘𝗡𝗜𝗘𝗗 ➤ 𝗡𝗢𝗧 𝗦𝗨𝗕𝗦𝗖𝗥𝗜𝗕𝗘𝗗",
            show_alert=True
        )
# ======================
# 🔐 لوحة التحكم الإدارية
# ======================
def admin_main_menu():
    markup = types.InlineKeyboardMarkup()
    btns = [
        types.InlineKeyboardButton("📥 Add Combo", callback_data="admin_add_combo"),
        types.InlineKeyboardButton("🗑️ Delete Combo", callback_data="admin_del_combo"),
        types.InlineKeyboardButton("📊 Stats", callback_data="admin_stats"),
        types.InlineKeyboardButton("📄 Full Report", callback_data="admin_full_report"),
        types.InlineKeyboardButton("🚫 Ban User", callback_data="admin_ban"),
        types.InlineKeyboardButton("✅ Unban User", callback_data="admin_unban"),
        types.InlineKeyboardButton("📢 Broadcast All", callback_data="admin_broadcast_all"),
        types.InlineKeyboardButton("📨 Broadcast User", callback_data="admin_broadcast_user"),
        types.InlineKeyboardButton("👤 User Info", callback_data="admin_user_info"),
        types.InlineKeyboardButton("🔒 Toggle Force Sub", callback_data="toggle_force_sub"),
        types.InlineKeyboardButton("✏️ Rename Range", callback_data="admin_rename_range"),
    ]
    for i in range(0, len(btns), 2):
        markup.row(*btns[i:i+2])
    return markup

@bot.callback_query_handler(func=lambda call: call.data == "admin_panel")
def admin_panel(call):
    if not is_admin(call.from_user.id):
        return
    bot.edit_message_text("🔐 Admin Panel", call.message.chat.id, call.message.message_id, reply_markup=admin_main_menu())

@bot.callback_query_handler(func=lambda call: call.data == "admin_add_combo")
def admin_add_combo(call):
    if not is_admin(call.from_user.id):
        return
    user_states[call.from_user.id] = "waiting_combo_file"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("📤 𝗨𝗣𝗟𝗢𝗔𝗗 𝗖𝗢𝗠𝗕𝗢 𝗙𝗜𝗟𝗘 ⚡ 𝗧𝗫𝗧 𝗢𝗡𝗟𝗬", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.message_handler(content_types=['document'])
def handle_combo_file(message):
    if not is_admin(message.from_user.id):
        return
    
    if user_states.get(message.from_user.id) != "waiting_combo_file":
        return
    
    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        content = downloaded_file.decode('utf-8', errors='ignore')
        
        all_phone_numbers = []
        
        for line in content.splitlines():
            line = line.strip()
            if not line:
                continue
            
            clean_line = re.sub(r'[^\d\+]', '', line)
            numbers = re.findall(r'\d{8,15}', clean_line)
            
            for phone in numbers:
                if phone.startswith('0'):
                    phone = phone[1:]
                
                if len(phone) >= 8:
                    all_phone_numbers.append(phone)
        
        if not all_phone_numbers:
            bot.reply_to(message, "❌ لم أعثر على أرقام هواتف في الملف!")
            if message.from_user.id in user_states:
                del user_states[message.from_user.id]
            return
        
        country_code = None
        country_name = "غير معروف"
        country_flag = "🌍"
        
        sample_numbers = all_phone_numbers[:20] if len(all_phone_numbers) > 20 else all_phone_numbers
        
        sorted_codes = sorted(COUNTRY_CODES.keys(), key=len, reverse=True)
        code_counts = {}
        
        for phone in sample_numbers:
            for code in sorted_codes:
                if phone.startswith(code):
                    code_counts[code] = code_counts.get(code, 0) + 1
                    break
        
        if code_counts:
            sorted_counts = sorted(code_counts.items(), key=lambda x: x[1], reverse=True)
            winning_code, win_count = sorted_counts[0]
            
            if win_count >= len(sample_numbers) * 0.3:
                country_code = winning_code
                country_name, country_flag = COUNTRY_CODES.get(winning_code, ("غير معروف", "🌍"))
        
        if not country_code:
            full_code_counts = {}
            
            for phone in all_phone_numbers[:100]:
                for code in sorted_codes:
                    if phone.startswith(code):
                        full_code_counts[code] = full_code_counts.get(code, 0) + 1
                        break
            
            if full_code_counts:
                sorted_full = sorted(full_code_counts.items(), key=lambda x: x[1], reverse=True)
                best_code, best_count = sorted_full[0]
                
                if best_count >= 5:
                    country_code = best_code
                    country_name, country_flag = COUNTRY_CODES.get(best_code, ("غير معروف", "🌍"))
        
        if not country_code:
            sample_display = "\n".join([f"- `{num[:15]}...`" for num in sample_numbers[:5]])
            
            bot.reply_to(message, f"""
❌ 𝗖𝗢𝗨𝗡𝗧𝗥𝗬 𝗗𝗘𝗧𝗘𝗖𝗧𝗜𝗢𝗡 𝗙𝗔𝗜𝗟𝗘𝗗 ⚠️

━━━━━━━━━━━━━━━━━━
📊 𝗙𝗜𝗟𝗘 𝗔𝗡𝗔𝗟𝗬𝗦𝗜𝗦
━━━━━━━━━━━━━━━━━━
• 𝗧𝗢𝗧𝗔𝗟 𝗡𝗨𝗠𝗕𝗘𝗥𝗦: {len(all_phone_numbers)}
• 𝗦𝗔𝗠𝗣𝗟𝗘 𝗗𝗔𝗧𝗔:
{sample_display}

━━━━━━━━━━━━━━━━━━
💡 𝗦𝗬𝗦𝗧𝗘𝗠 𝗥𝗘𝗤𝗨𝗜𝗥𝗘𝗠𝗘𝗡𝗧𝗦
━━━━━━━━━━━━━━━━━━
• Numbers must include country code
• Example: 20 (EG), 966 (SA)
• Country must exist in database

⚡ 𝗠𝗢𝗡𝗦𝗧𝗘𝗥 𝗝𝗔𝗖𝗞 𝗔𝗡𝗔𝗟𝗬𝗦𝗜𝗦 𝗙𝗔𝗜𝗟𝗘𝗗
""", parse_mode="Markdown")
            
            if message.from_user.id in user_states:
                del user_states[message.from_user.id]
            return
        
        save_combo(country_code, all_phone_numbers)
        
        success_msg = f"""
✅ 𝗖𝗢𝗠𝗕𝗢 𝗦𝗨𝗖𝗖𝗘𝗦𝗦𝗙𝗨𝗟𝗟𝗬 𝗦𝗔𝗩𝗘𝗗 ⚡

━━━━━━━━━━━━━━━━━━
{country_flag} 𝗖𝗢𝗨𝗡𝗧𝗥𝗬: {country_name}
📞 𝗖𝗢𝗗𝗘: +{country_code}
🔢 𝗧𝗢𝗧𝗔𝗟 𝗡𝗨𝗠𝗕𝗘𝗥𝗦: {len(all_phone_numbers)}
🕒 𝗧𝗜𝗠𝗘: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
━━━━━━━━━━━━━━━━━━

⚡ 𝗠𝗢𝗡𝗦𝗧𝗘𝗥 𝗝𝗔𝗖𝗞 𝗦𝗬𝗦𝗧𝗘𝗠 𝗢𝗣𝗘𝗥𝗔𝗧𝗜𝗢𝗡 𝗖𝗢𝗠𝗣𝗟𝗘𝗧𝗘
"""
        
        bot.reply_to(message, success_msg, parse_mode="Markdown")
        
        if message.from_user.id in user_states:
            del user_states[message.from_user.id]
        
        print(f"🎉 𝗦𝗔𝗩𝗘𝗗 {len(all_phone_numbers)} 𝗡𝗨𝗠𝗕𝗘𝗥𝗦 ⚡ 𝗖𝗢𝗨𝗡𝗧𝗥𝗬ـ {country_code}")
        
    except Exception as e:
        error_trace = traceback.format_exc()
        print(f"🔥 𝗦𝗬𝗦𝗧𝗘𝗠 𝗙𝗔𝗜𝗟𝗨𝗥𝗘أ: {error_trace}")

        bot.reply_to(message, f"""
❌ **❌ 𝗨𝗡𝗘𝗫𝗣𝗘𝗖𝗧𝗘𝗗 𝗦𝗬𝗦𝗧𝗘𝗠 𝗘𝗥𝗥𝗢𝗥 ⚠️**

**💥 𝗗𝗘𝗧𝗔𝗜𝗟𝗦:** {str(e)}
        """)
        
        if message.from_user.id in user_states:
            del user_states[message.from_user.id]

@bot.callback_query_handler(func=lambda call: call.data == "admin_del_combo")
def admin_del_combo(call):
    if not is_admin(call.from_user.id):
        return
    
    combos = get_all_combos()
    if not combos:
        bot.answer_callback_query(call.id, "❎𝗡𝗼 𝗖𝗼𝗺𝗯𝗼 𝗗𝗲𝘁𝗲𝗰𝘁𝗲𝗱 𝗠𝗝⚠️", show_alert=True)
        return
    
    markup = types.InlineKeyboardMarkup()
    for code in combos:
        if code in COUNTRY_CODES:
            name, flag = COUNTRY_CODES[code]
            markup.add(types.InlineKeyboardButton(f"{flag} {name}", callback_data=f"del_combo_{code}"))
    
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("🗑 𝘾𝙃𝙊𝙊𝙎𝙀 𝘾𝙊𝙈𝘽𝙊 ➤ 𝙏𝙊 𝘿𝙀𝙇𝙀𝙏𝙀 ⚠:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("del_combo_"))
def confirm_del_combo(call):
    if not is_admin(call.from_user.id):
        return
    
    code = call.data.split("_", 2)[2]
    delete_combo(code)
    
    if code in COUNTRY_CODES:
        name, flag = COUNTRY_CODES[code]
        message = f"🗑 𝘾𝙊𝙈𝘽𝙊 𝙍𝙀𝙈𝙊𝙑𝙀𝘿 ➤ 𝙏𝙍𝘼𝘾𝙀 𝘾𝙇𝙀𝘼𝙉𝙀𝘿 ⚠️\n: {flag} {name}"
    else:
        message = f"🗑 𝘾𝙊𝙈𝘽𝙊 𝙍𝙀𝙈𝙊𝙑𝙀𝘿 ➤ 𝙊𝙋𝙀𝙍𝘼𝙏𝙄𝙊𝙉 𝙎𝙐𝘾𝘾𝙀𝙎𝙎 ⚡: {code}"
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text(message, call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "admin_stats")
def admin_stats(call):
    if not is_admin(call.from_user.id):
        return
    
    total_users = len(get_all_users())
    combos = get_all_combos()
    
    total_numbers = 0
    for code in combos:
        numbers = get_combo(code)
        total_numbers += len(numbers)
    
    otp_count = len(get_otp_logs())
    token_valid = crapi.check_token_valid()
    api_status = "🟢 𝙊𝙉𝙇𝙄𝙉𝙀 ➤ 𝙍𝙀𝘼𝘿𝙔" if token_valid else "🔴 𝙊𝙁𝙁𝙇𝙄𝙉𝙀 ➤ 𝘿𝙄𝙎𝘼𝘽𝙇𝙀𝘿"
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    
    stats_msg = f"""
📊 𝘽𝙊𝙏 𝙇𝙄𝙑𝙀 𝙎𝙏𝘼𝙏𝙎 ⚡

━━━━━━━━━━━━━━━━━━
👥 𝙐𝙎𝙀𝙍𝙎: {total_users}
🌐 𝘾𝙊𝙐𝙉𝙏𝙍𝙄𝙀𝙎: {len(combos)}
📞 𝙉𝙐𝙈𝘽𝙀𝙍𝙎: {total_numbers}
🔑 𝙊𝙏𝙋: {otp_count}
📡 𝘼𝙋𝙄: {api_status}
👑 𝘼𝘿𝙈𝙄𝙉𝙎: {len(ADMIN_IDS)}

⚡ 𝙎𝙔𝙎𝙏𝙀𝙈 𝘾𝙊𝙍𝙀 𝘼𝘾𝙏𝙄𝙑𝙀 ⚡

𝗔𝗩𝗔𝗜𝗟𝗔𝗕𝗟𝗘 𝗖𝗢𝗨𝗡𝗧𝗥𝗜𝗘𝗦:
"""
    
    for code in combos:
        if code in COUNTRY_CODES:
            name, flag = COUNTRY_CODES[code]
            numbers = get_combo(code)
            stats_msg += f"{flag} {name}: {len(numbers)} رقم\n"
    
    bot.edit_message_text(stats_msg, call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: call.data == "admin_full_report")
def admin_full_report(call):
    if not is_admin(call.from_user.id):
        return
    
    try:
        report = "📊 𝙎𝙔𝙎𝙏𝙀𝙈 𝙁𝙐𝙇𝙇 𝙍𝙀𝙋𝙊𝙍𝙏 ⚡\n" + "="*40 + "\n\n"

        report += "👥 𝙐𝙎𝙀𝙍 𝙇𝙊𝙂 𝘿𝘼𝙏𝘼:\n"

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT * FROM users")
        users = c.fetchall()

        for u in users:
            status = "🔴 𝘽𝘼𝙉𝙉𝙀𝘿" if u[6] else "🟢 𝘼𝘾𝙏𝙄𝙑𝙀"
            report += f"🆔: {u[0]} | 👤: @{u[1] or 'N/A'} | 📞: {u[5] or 'N/A'} | 🚫: {status}\n"
        
        report += "\n" + "="*40 + "\n\n"
        report += "🔑 𝗢𝗧𝗣 𝗟𝗢𝗚 𝗗𝗔𝗧𝗔 ⚡:\n"
        
        c.execute("SELECT * FROM otp_logs ORDER BY id DESC LIMIT 50")
        logs = c.fetchall()
        
        for log in logs:
            report += f"📞: {log[2]} | 🔑: {log[5]} | 👤: {log[5] or 'N/A'} | 🕒: {log[10]}\n"
        
        conn.close()
        
        report += "\n" + "="*40 + "\n\n"
        report += "⏰ التقرير: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open("bot_report.txt", "w", encoding="utf-8") as f:
            f.write(report)
        
        with open("bot_report.txt", "rb") as f:
            bot.send_document(call.from_user.id, f)
        
        os.remove("bot_report.txt")
        bot.answer_callback_query(call.id, "✅ تم إرسال التقرير!")
        
    except Exception as e:
        bot.answer_callback_query(call.id, f"❌ خطأ: {e}")

@bot.callback_query_handler(func=lambda call: call.data == "admin_ban")
def admin_ban_step1(call):
    if not is_admin(call.from_user.id):
        return
    
    user_states[call.from_user.id] = "ban_user"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("🚫 𝘽𝘼𝙉 𝙏𝘼𝙍𝙂𝙀𝙏 ➤ 𝙀𝙉𝙏𝙀𝙍 𝙐𝙎𝙀𝙍 𝙄𝘿 ⚡:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.message_handler(func=lambda msg: user_states.get(msg.from_user.id) == "ban_user")
def admin_ban_step2(message):
    try:
        uid = int(message.text)
        ban_user(uid)
        bot.reply_to(message, f"🚫 𝗨𝗦𝗘𝗥 𝗕𝗔𝗡𝗡𝗘𝗗 𝗦𝗨𝗖𝗖𝗘𝗦𝗦𝗙𝗨𝗟𝗟𝗬 ⚡ ID: {uid}")
        if message.from_user.id in user_states:
            del user_states[message.from_user.id]
    except:
        bot.reply_to(message, "❌ 𝙄𝘿 𝙍𝙀𝙅𝙀𝘾𝙏𝙀𝘿 ➤ 𝙄𝙉𝘾𝙊𝙍𝙍𝙀𝘾𝙏 𝙁𝙊𝙍𝙈𝘼𝙏 ⚡")

@bot.callback_query_handler(func=lambda call: call.data == "admin_unban")
def admin_unban_step1(call):
    if not is_admin(call.from_user.id):
        return
    
    user_states[call.from_user.id] = "unban_user"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("🚨 𝙐𝙉𝘽𝘼𝙉 𝙏𝘼𝙍𝙂𝙀𝙏 ➤ 𝙀𝙉𝙏𝙀𝙍 𝙐𝙎𝙀𝙍 𝙄𝘿 ⚡:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.message_handler(func=lambda msg: user_states.get(msg.from_user.id) == "unban_user")
def admin_unban_step2(message):
    try:
        uid = int(message.text)
        unban_user(uid)
        bot.reply_to(message, f"[✔] User {uid} unblocked successfully")
        if message.from_user.id in user_states:
            del user_states[message.from_user.id]
    except:
        bot.reply_to(message, "[✖] Invalid identifier...")

@bot.callback_query_handler(func=lambda call: call.data == "admin_broadcast_all")
def admin_broadcast_all_step1(call):
    if not is_admin(call.from_user.id):
        return
    
    user_states[call.from_user.id] = "broadcast_all"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("Send the broadcast message to everyone 👑:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.message_handler(func=lambda msg: user_states.get(msg.from_user.id) == "broadcast_all")
def admin_broadcast_all_step2(message):
    users = get_all_users()
    success = 0
    
    for uid in users:
        try:
            bot.send_message(uid, message.text)
            success += 1
        except:
            pass
    
    bot.reply_to(message, f"✅ Successfully sent to {success}/{len(users)} users 👑")
    if message.from_user.id in user_states:
        del user_states[message.from_user.id]

@bot.callback_query_handler(func=lambda call: call.data == "admin_broadcast_user")
def admin_broadcast_user_step1(call):
    if not is_admin(call.from_user.id):
        return
    
    user_states[call.from_user.id] = "broadcast_user_id"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("Enter User ID 👤:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.message_handler(func=lambda msg: user_states.get(msg.from_user.id) == "broadcast_user_id")
def admin_broadcast_user_step2(message):
    try:
        uid = int(message.text)
        user_states[message.from_user.id] = f"broadcast_msg_{uid}"
        bot.reply_to(message, "𝙎𝙀𝙉𝘿 𝙈𝙀𝙎𝙎𝘼𝙂𝙀:")
    except:
        bot.reply_to(message, "❌ 𝙄𝘿 𝙍𝙀𝙅𝙀𝘾𝙏𝙀𝘿 ➤ 𝙁𝙊𝙍𝙈𝘼𝙏 𝙀𝙍𝙍𝙊𝙍 ⚡!")

@bot.message_handler(func=lambda msg: user_states.get(msg.from_user.id, "").startswith("broadcast_msg_"))
def admin_broadcast_user_step3(message):
    uid = int(user_states[message.from_user.id].split("_")[2])
    try:
        bot.send_message(uid, message.text)
        bot.reply_to(message, f"✅ Message successfully sent to user {uid} 👑")
    except Exception as e:
        bot.reply_to(message, f"❌ فشل: {e}")
    
    if message.from_user.id in user_states:
        del user_states[message.from_user.id]

@bot.callback_query_handler(func=lambda call: call.data == "admin_user_info")
def admin_user_info_step1(call):
    if not is_admin(call.from_user.id):
        return
    
    user_states[call.from_user.id] = "get_user_info"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("🆔 𝗘𝗡𝗧𝗘𝗥 𝗨𝗦𝗘𝗥 𝗜𝗗 ⚡:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.message_handler(func=lambda msg: user_states.get(msg.from_user.id) == "get_user_info")
def admin_user_info_step2(message):
    try:
        uid = int(message.text)
        user = get_user(uid)
        
        if not user:
            bot.reply_to(message, "❌ 𝗨𝗦𝗘𝗥 𝗡𝗢𝗧 𝗙𝗢𝗨𝗡𝗗 ⚠️")
        else:
            status = "🔴 𝗕𝗔𝗡𝗡𝗘𝗗" if user[6] else "🟢 𝗔𝗖𝗧𝗜𝗩𝗘"    
            info = f"""
👤 𝗨𝗦𝗘𝗥 𝗜𝗡𝗙𝗢𝗥𝗠𝗔𝗧𝗜𝗢𝗡 ⚡

🆔 𝗜𝗗: {user[0]}
👤 𝗨𝗦𝗘𝗥𝗡𝗔𝗠𝗘: @{user[1] or 'N/A'}
📛 𝗡𝗔𝗠𝗘: {user[2] or ''} {user[3] or ''}

📞 𝗩𝗜𝗥𝗧𝗨𝗔𝗟 𝗡𝗨𝗠𝗕𝗘𝗥: {user[5] or 'N/A'}
🌍 𝗖𝗢𝗨𝗡𝗧𝗥𝗬 𝗖𝗢𝗗𝗘: {user[4] or 'N/A'}

🚫 𝗦𝗧𝗔𝗧𝗨𝗦: {status}

⚡ 𝗦𝗬𝗦𝗧𝗘𝗠 𝗗𝗔𝗧𝗔 𝗟𝗢𝗔𝗗𝗘𝗗 ⚡
            """
            bot.reply_to(message, info, parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, f"❌ Operation Failed: {e} ⚠️")
    
    if message.from_user.id in user_states:
        del user_states[message.from_user.id]


@bot.callback_query_handler(func=lambda call: call.data == "toggle_force_sub")
def toggle_force_sub(call):
    if not is_admin(call.from_user.id):
        return
    if is_force_sub_enabled():
        set_setting("force_sub","off")
        bot.answer_callback_query(call.id,"❌ 𝗙𝗢𝗥𝗖𝗘 𝗦𝗨𝗕𝗦𝗖𝗥𝗜𝗣𝗧𝗜𝗢𝗡 𝗗𝗘𝗔𝗖𝗧𝗜𝗩𝗔𝗧𝗘𝗗 ⚠️")
    else:
        set_setting("force_sub","on")
        bot.answer_callback_query(call.id,"✅ 𝗙𝗢𝗥𝗖𝗘 𝗦𝗨𝗕𝗦𝗖𝗥𝗜𝗣𝗧𝗜𝗢𝗡 𝗔𝗖𝗧𝗜𝗩𝗘 ⚡")


@bot.callback_query_handler(func=lambda call: call.data == "admin_rename_range")
def admin_rename_range(call):
    if not is_admin(call.from_user.id):
        return
    combos = get_all_combos()
    markup = types.InlineKeyboardMarkup()
    for code in combos:
        name = get_combo_name(code)
        markup.add(types.InlineKeyboardButton(name, callback_data=f"rename_{code}"))
    markup.add(types.InlineKeyboardButton("🔙 Back", callback_data="admin_panel"))
    bot.edit_message_text("𝙎𝙀𝙇𝙀𝘾𝙏 𝙍𝙄𝙉𝙂 𝙏𝙊 𝙍𝙀𝙉𝘼𝙈𝙀:", call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("rename_"))
def rename_range(call):
    if not is_admin(call.from_user.id):
        return
    code = call.data.split("_",1)[1]
    user_states[call.from_user.id] = f"rename_range_{code}"
    bot.send_message(call.from_user.id,"✏️ 𝙎𝙀𝙉𝘿 𝙉𝙀𝙒 𝙍𝙄𝙉𝙂 𝙉𝘼𝙈𝙀:")

@bot.message_handler(func=lambda m: str(user_states.get(m.from_user.id,"")).startswith("rename_range_"))
def rename_range_save(message):
    code = user_states[message.from_user.id].split("_",2)[2]
    new_name = message.text.strip()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE combos SET custom_name=? WHERE country_code=?", (new_name,code))
    conn.commit()
    conn.close()
    bot.reply_to(message,f"✅ 𝙍𝙄𝙉𝙂 𝙉𝘼𝙈𝙀 𝘾𝙃𝘼𝙉𝙂𝙀𝘿 → {new_name}")
    del user_states[message.from_user.id]


# ======================
# 🔄 الحلقة الرئيسية - النسخة المحدثة
# ======================
def api_main_loop_updated():
    """الحلقة الرئيسية بنفس شكل BODY.py"""
    print("=" * 60)
    print("🚀 𝗦𝗧𝗔𝗥𝗧𝗜𝗡𝗚 𝗢𝗧𝗣 𝗕𝗢𝗧 - MJ.py (UPDATED VERSION)")
    print(f"👑 𝐎𝐰𝐧𝐞𝐫: {OWNER_ID}")
    print(f"👥 𝐀𝐝𝐦𝐢𝐧𝐬: {len(ADMIN_IDS)} مستخدم")
    print(f"📢 𝐆𝐫𝐨𝐮𝐩/𝐂𝐡𝐚𝐧𝐧𝐞𝐥: {CHAT_IDS[0]}")
    print(f"🔗 𝐀𝐩𝐢: {API_URL}")
    print("=" * 60)
    print("✅ 𝐒𝐲𝐬𝐭𝐞𝐦 𝐢𝐧𝐢𝐭𝐢𝐚𝐥𝐢𝐳𝐞𝐝 𝐬𝐮𝐜𝐜𝐞𝐬𝐬𝐟𝐮𝐥𝐥𝐲...")
    print("=" * 60)
    
    processed_messages = set()
    error_count = 0
    
    while True:
        try:
            current_time = datetime.now().strftime("%H:%M:%S")
            
            if error_count > 10:
                print("⚠️ Error limit exceeded, restarting in 1 minute.....")
                time.sleep(60)
                error_count = 0
                continue
            
            print(f"[{current_time}] 🔍 𝙁𝙀𝙏𝘾𝙃𝙄𝙉𝙂 𝙈𝙀𝙎𝙎𝘼𝙂𝙀𝙎 𝙁𝙍𝙊𝙈 𝘼𝙋𝙄......")
            
            messages = crapi.fetch_messages(records=100, hours_back=1)
            
            if isinstance(messages, list):
                print(f"📨 𝐅𝐞𝐭𝐜𝐡𝐞𝐝 {len(messages)} 𝐌𝐞𝐬𝐬𝐚𝐠𝐞𝐬 ✉️")
                
                new_count = 0
                for msg in messages:
                    if not isinstance(msg, dict):
                        continue
                    
                    msg_key = f"{msg.get('dt')}_{msg.get('num')}_{hash(msg.get('message', ''))}"
                    
                    if msg_key not in processed_messages:
                        try:
                            if process_and_send_message_new(msg):
                                new_count += 1
                            processed_messages.add(msg_key)
                        except Exception as e:
                            print(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐏𝐫𝐨𝐜𝐞𝐬𝐬𝐢𝐧𝐠 𝐌𝐞𝐬𝐬𝐚𝐠𝐞 ⚠️: {e}")
                            traceback.print_exc()
                
                if new_count > 0:
                    print(f"✨ 𝗦𝗲𝗻𝘁 {new_count} 𝗻𝗲𝘄 𝗺𝗲𝘀𝘀𝗮𝗴𝗲𝘀 🚀")
                else:
                    print("[⏭] No new messages found...")
                
                error_count = 0
            else:
                print(f"[{current_time}] ⚠️🧾 𝗗𝗮𝘁𝗮: 𝗡𝗢𝗧 𝗙𝗢𝗨𝗡𝗗")
                error_count += 1
            
            if len(processed_messages) > 1000:
                processed_messages = set(list(processed_messages)[-500:])
            
        except KeyboardInterrupt:
            print("\n🛑 𝗦𝘁𝗮𝘁𝘂𝘀: 𝗢𝗙𝗙𝗟𝗜𝗡𝗘...")
            break
        except requests.exceptions.RequestException as e:
            print(f"❌ 𝗡𝗘𝗧𝗪𝗢𝗥𝗞 𝗖𝗢𝗡𝗡𝗘𝗖𝗧𝗜𝗢𝗡 𝗘𝗥𝗥𝗢𝗥: {e}")
            error_count += 1
            time.sleep(30)
        except Exception as e:
            print(f"❌ 𝗘𝗥𝗥𝗢𝗥: {e}")
            traceback.print_exc()
            error_count += 1
        
        time.sleep(REFRESH_INTERVAL)

# ======================
# ▶️ تشغيل البوت
# ======================
def run_bot():
    print("[🤖] 𝗧𝗘𝗟𝗘𝗚𝗥𝗔𝗠 𝗕𝗢𝗧 𝗦𝗬𝗦𝗧𝗘𝗠 𝗔𝗖𝗧𝗜𝗩𝗔𝗧𝗘𝗗 ⚡...")
    
    while True:
        try:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 🔄 بدأ البوت...")
            bot.polling(none_stop=True, timeout=60)
        except KeyboardInterrupt:
            print("\n⛔ 𝗕𝗢𝗧 𝗗𝗘𝗔𝗖𝗧𝗜𝗩𝗔𝗧𝗘𝗗 𝗕𝗬 𝗨𝗦𝗘𝗥 ⚠")
            break
        except Exception as e:
            print(f"❌ 𝘽𝙤𝙩 𝙀𝙧𝙧𝙤𝙧 ➤ 𝙎𝙮𝙨𝙩𝙚𝙢 𝘾𝙧𝙖𝙨𝙝: {e}")
            traceback.print_exc()
            print("🔄 𝗕𝗢𝗧 𝗥𝗘𝗕𝗢𝗢𝗧 𝗜𝗡 10𝗦 ⚡ 𝗣𝗥𝗘𝗣𝗔𝗥𝗘 𝗙𝗢𝗥 𝗥𝗘𝗟𝗢𝗔𝗗...")
            time.sleep(10)

# ======================
# ♻️ دالة الحفاظ على الاتصال
# ======================
def keep_alive_ping():
    while True:
        try:
            bot.get_me()
            print(f"[{datetime.now().strftime('%H:%M:%S')}] ♻️ Ping successful")
        except Exception as e:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] ⚠️ Ping failed: {e}")
        time.sleep(300)

# ======================
# 🚀 تشغيل النظام الرئيسي
# ======================
if __name__ == "__main__":
    print("=" * 60)
    print("📋 𝗦𝗬𝗦𝗧𝗘𝗠 𝗖𝗢𝗡𝗙𝗜𝗚 𝗗𝗘𝗧𝗔𝗜𝗟𝗦 ⚙️")
    print(f"👑 𝙊𝙬𝙣𝙚𝙧: {OWNER_ID}")
    print(f"👥 𝘼𝙙𝙢𝙞𝙣𝙨: {ADMIN_IDS}")
    print(f"📢 𝘾𝙝𝙖𝙣𝙣𝙚𝙡: {CHAT_IDS[0]}")
    print(f"📢 𝘾𝙝𝙖𝙣𝙚𝙡 1: {CHANNEL_1_URL}")
    print(f"📢 𝘾𝙝𝙖𝙣𝙣𝙚𝙡 2: {CHANNEL_2_URL}")
    print(f"👤 𝙊𝙬𝙣𝙚𝙧 1: {OWNER_1_LINK}")
    print(f"👤 𝙊𝙬𝙣𝙚𝙧 2: {OWNER_2_LINK}")
    print("=" * 60)
    
    try:
        bot_thread = threading.Thread(target=run_bot, daemon=True, name="TelegramBot")
        bot_thread.start()
        
        print("✅ 𝗕𝗢𝗧 𝗖𝗢𝗥𝗘 𝗧𝗛𝗥𝗘𝗔𝗗 𝗔𝗖𝗧𝗜𝗩𝗘 ⚡")
        time.sleep(5)
        
        ping_thread = threading.Thread(target=keep_alive_ping, daemon=True, name="KeepAlivePing")
        ping_thread.start()
        
        print("✅ 𝙆𝙚𝙚𝙥-𝘼𝙡𝙞𝙫𝙚 𝙎𝙮𝙨𝙩𝙚𝙢 ➤ 𝙏𝙝𝙧𝙚𝙖𝙙 𝙍𝙪𝙣𝙣𝙞𝙣𝙜")
        
        # استخدام النسخة المحدثة من الحلقة الرئيسية
        api_main_loop_updated()
        
    except KeyboardInterrupt:
        print("\n\n⛔ 𝙎𝙮𝙨𝙩𝙚𝙢 𝙏𝙚𝙧𝙢𝙞𝙣𝙖𝙩𝙚𝙙 ➤ 𝙐𝙨𝙚𝙧 𝙎𝙩𝙤𝙥")
    except Exception as e:
        print(f"\n\n💥 𝙈𝙖𝙞𝙣 𝙀𝙧𝙧𝙤𝙧♻️: {e}")
        traceback.print_exc()
    finally:
        print("🔄 🔄 𝙍𝙚𝙨𝙩𝙖𝙧𝙩𝙞𝙣𝙜 𝙎𝙮𝙨𝙩𝙚𝙢 ➤ 𝙍𝙚𝙛𝙧𝙚𝙨𝙝 𝙄𝙣 𝙋𝙧𝙤𝙜𝙧𝙚𝙨𝙨...")
        time.sleep(5)
