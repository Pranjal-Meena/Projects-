"""
NOURISH: Configuration and Global Constants
Personalised Nutrition & Lifestyle Companion
"""
import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
DB_PATH = DATA_DIR / "nourish.db"
UPLOAD_DIR = DATA_DIR / "uploads"

# Ensure runtime directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Application Identity
APP_NAME = "Nourish"
APP_TAGLINE = "Eat well. Explore more. Grow a little."
APP_VERSION = "1.0.0"

# Design & Theme Palette (Sage Green, Cream, Pastel Yellow, Soft Beige)
THEME = {
    "primary": "#588157",          # Deep Sage Green
    "primary_light": "#A3B18A",    # Soft Sage
    "primary_dark": "#3A5A40",     # Forest Slate
    "background": "#FAF7F2",       # Warm Cream
    "card_bg": "#FFFFFF",          # Crisp Clean White
    "accent_yellow": "#FEF08A",    # Pastel Sunshine
    "accent_yellow_dark": "#EAB308",# Warm Amber
    "soft_beige": "#E9DCC9",       # Oat/Beige
    "warm_earth": "#D4A373",       # Earth Ochre
    "text_dark": "#283618",        # Deep Herb Slate
    "text_muted": "#606C38",       # Muted Olive
    "text_secondary": "#64748B",   # Slate Grey
    "border_light": "#E2E8F0",     # Subtle divider
    "danger": "#EF4444",           # Soft coral red
    "success": "#22C55E",          # Fresh leaf green
    "info": "#3B82F6",             # Sky blue
}

# Gamification & XP System
XP_ACTIONS = {
    "log_meal": 25,
    "photo_log_meal": 35,
    "log_water": 10,
    "log_lifestyle": 20,
    "passport_stamp": 45,
    "mood_discover": 15,
    "fridge_recipe_cook": 30,
    "daily_checkin": 15,
}

XP_PER_LEVEL = 100

# Companion Profiles
COMPANION_TYPES = {
    "sproutley": {
        "name": "Sproutley",
        "title": "The Mindful Seedling",
        "description": "A cheerful baby shoot who thrives on balanced meals and sunny hydration.",
        "icon": "🌱",
        "element": "Sprout",
        "color": "#588157"
    },
    "berry": {
        "name": "Berry",
        "title": "The Vibrant Blossom",
        "description": "Loves colorful fruits, fresh salads, and celebrating small daily wins.",
        "icon": "🍓",
        "element": "Blossom",
        "color": "#E76F51"
    },
    "boba": {
        "name": "Boba",
        "title": "The Zen Succulent",
        "description": "A calm, grounded succulent in a mini pot who values steady daily routines.",
        "icon": "🪴",
        "element": "Succulent",
        "color": "#2A9D8F"
    },
    "fern": {
        "name": "Fern",
        "title": "The Curious Explorer",
        "description": "Always eager to discover new world cuisines and fill the Food Passport.",
        "icon": "🌿",
        "element": "Fern",
        "color": "#3A5A40"
    }
}

# Companion Accessories
ACCESSORIES = [
    {"id": "none", "name": "Natural", "unlock_level": 1, "is_premium": False, "icon": "✨"},
    {"id": "sun_hat", "name": "Straw Sun Hat", "unlock_level": 2, "is_premium": False, "icon": "👒"},
    {"id": "cute_scarf", "name": "Pastel Cozy Scarf", "unlock_level": 3, "is_premium": False, "icon": "🧣"},
    {"id": "flower_pin", "name": "Morning Flower Pin", "unlock_level": 4, "is_premium": False, "icon": "🌸"},
    {"id": "explorer_glasses", "name": "Explorer Specs", "unlock_level": 5, "is_premium": False, "icon": "👓"},
    {"id": "watering_can", "name": "Mini Watering Can", "unlock_level": 6, "is_premium": False, "icon": "🚿"},
    {"id": "golden_crown", "name": "Golden Flora Crown", "unlock_level": 1, "is_premium": True, "icon": "👑"},
    {"id": "chef_hat", "name": "Little Gourmet Hat", "unlock_level": 1, "is_premium": True, "icon": "👨‍🍳"},
]

# Garden Plants & Decor Tiers
GARDEN_DECOR_CATALOG = [
    {"key": "clover_patch", "name": "Lucky Clover Patch", "type": "flora", "cost_xp": 50, "icon": "🍀", "desc": "Lush fresh ground cover"},
    {"key": "sunflower_row", "name": "Sunny Sunflowers", "type": "flora", "cost_xp": 120, "icon": "🌻", "desc": "Bright blooms facing the morning sun"},
    {"key": "lavender_pot", "name": "Aromatic Lavender Pot", "type": "flora", "cost_xp": 180, "icon": "🪻", "desc": "Calming, fragrant purple sprays"},
    {"key": "herb_planter", "name": "Kitchen Herb Planter", "type": "flora", "cost_xp": 250, "icon": "🪴", "desc": "Fresh mint, coriander, and basil"},
    {"key": "zen_stones", "name": "Mindful Zen Stones", "type": "decor", "cost_xp": 100, "icon": "🪨", "desc": "Smooth stacked river balancing pebbles"},
    {"key": "fairy_lights", "name": "Canopy Fairy Lights", "type": "decor", "cost_xp": 220, "icon": "✨", "desc": "Soft glowing warm night lanterns"},
    {"key": "bird_bath", "name": "Stone Bird Bath", "type": "decor", "cost_xp": 320, "icon": "🕊️", "desc": "Invites singing garden visitors"},
    {"key": "greenhouse", "name": "Glass Mini Greenhouse", "type": "decor", "cost_xp": 500, "icon": "🏡", "desc": "Exclusive sheltered botanical dome (VIP)"},
]

# Mood-to-Meal Engine Moods
MOOD_OPTIONS = {
    "comforting": {
        "label": "I want something comforting",
        "icon": "🍲",
        "description": "Warm, grounding, nourishing meals that feel like a gentle hug.",
        "keywords": ["warm", "soup", "dal", "curry", "rice", "khichdi", "pasta", "stew", "porridge"]
    },
    "refreshing": {
        "label": "I want something refreshing",
        "icon": "🥗",
        "description": "Crisp, hydrating, vibrant bowls, smoothies and chilled wholesome plates.",
        "keywords": ["salad", "smoothie", "cucumber", "fruit", "sprouts", "cold", "citrus", "curd"]
    },
    "sweet": {
        "label": "I am craving something sweet",
        "icon": "🍓",
        "description": "Naturally sweet, satisfying, wholesome desserts and berry-packed treats.",
        "keywords": ["sweet", "fruit", "oats", "parfait", "kheer", "honey", "banana", "yogurt"]
    },
    "filling": {
        "label": "I want something filling",
        "icon": "🍛",
        "description": "Hearty, protein & complex carb-dense fuel for long study or active days.",
        "keywords": ["protein", "paneer", "chicken", "biryani", "roti", "chole", "beans", "grain"]
    },
    "light": {
        "label": "I want something light",
        "icon": "🫖",
        "description": "Easy on digestion, clean ingredients to keep you energized without slumber.",
        "keywords": ["light", "idli", "poha", "upma", "soup", "steamed", "herbal", "wrap"]
    },
    "surprise": {
        "label": "Surprise me!",
        "icon": "✨",
        "description": "Feeling adventurous? Let Nourish pick a wholesome culinary delight.",
        "keywords": []
    }
}

# Food Passport Cuisines
PASSPORT_CUISINES = [
    {"id": "indian_south", "name": "South Indian", "region": "India", "icon": "🥥", "accent": "#A3B18A", "featured": "Masala Dosa, Idli Sambhar, Appam"},
    {"id": "indian_north", "name": "North Indian", "region": "India", "icon": "🫓", "accent": "#D4A373", "featured": "Dal Makhani, Paneer Tikka, Paratha"},
    {"id": "mediterranean", "name": "Mediterranean", "region": "Southern Europe", "icon": "🫒", "accent": "#588157", "featured": "Hummus Bowl, Falafel, Greek Salad"},
    {"id": "italian", "name": "Italian", "region": "Europe", "icon": "🍅", "accent": "#E76F51", "featured": "Minestrone, Caprese, Vegetable Risotto"},
    {"id": "japanese", "name": "Japanese", "region": "East Asia", "icon": "🍙", "accent": "#2A9D8F", "featured": "Miso Soup, Veggie Roll, Teriyaki Tofu"},
    {"id": "mexican", "name": "Mexican", "region": "Americas", "icon": "🥑", "accent": "#EAB308", "featured": "Bean Burrito, Guacamole, Fajita Bowl"},
    {"id": "pan_asian", "name": "Pan-Asian", "region": "Asia", "icon": "🥢", "accent": "#3A5A40", "featured": "Pad Thai, Dim Sum, Rice Paper Rolls"},
]

# Supported Cities with Coordinates for Map Discovery
SUPPORTED_CITIES = {
    "Bengaluru": {"lat": 12.9716, "lon": 77.5946, "state": "Karnataka"},
    "Delhi NCR": {"lat": 28.6139, "lon": 77.2090, "state": "Delhi"},
    "Mumbai": {"lat": 19.0760, "lon": 72.8777, "state": "Maharashtra"},
    "Pune": {"lat": 18.5204, "lon": 73.8567, "state": "Maharashtra"},
    "Hyderabad": {"lat": 17.3850, "lon": 78.4867, "state": "Telangana"},
    "Chennai": {"lat": 13.0827, "lon": 80.2707, "state": "Tamil Nadu"},
    "Kolkata": {"lat": 22.5726, "lon": 88.3639, "state": "West Bengal"},
}

# Sample Sponsored / Partner Ads
SPONSORED_CARDS = [
    {
        "id": "ad_1",
        "brand": "FarmRoots Organic",
        "badge": "Eco Partner",
        "tagline": "Farm-fresh pesticide-free greens delivered to student dorms with 15% discount.",
        "cta": "Explore Farm Box",
        "code": "NOURISH15"
    },
    {
        "id": "ad_2",
        "brand": "OatCraft Plant Dairy",
        "badge": "Wellness Partner",
        "tagline": "Creamy oat milk barista blend with zero added sugar and fortified vitamin B12.",
        "cta": "Sample Carton",
        "code": "GROWGREEN"
    },
    {
        "id": "ad_3",
        "brand": "Campus NutriBites",
        "badge": "Student Partner",
        "tagline": "Wholesome roasted makhana & dry fruit trail mixes starting at just ₹40.",
        "cta": "Check Snacking Packs",
        "code": "STUDENTNOURISH"
    }
]
