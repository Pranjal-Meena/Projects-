"""
NOURISH: Database Management & Schema Definitions
SQLite relational backend with strict user isolation, parameterised queries,
and helper functions for nutrition, gamification, and lifestyle features.
"""
import sqlite3
import hashlib
import os
import json
from datetime import datetime, date, timedelta
from typing import Optional, Dict, List, Any, Tuple
from config import DB_PATH, XP_PER_LEVEL

def get_connection():
    """Returns a SQLite connection with row factory enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def hash_password(password: str, salt: Optional[bytes] = None) -> Tuple[str, str]:
    """
    Hashes a password securely using PBKDF2-HMAC-SHA256 with a unique salt.
    Returns (hex_hash, hex_salt).
    """
    if salt is None:
        salt = os.urandom(16)
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return hashed.hex(), salt.hex()

def verify_password(password: str, password_hash: str, salt_hex: str) -> bool:
    """Verifies a password against the stored hash and salt."""
    salt = bytes.fromhex(salt_hex)
    recalculated_hash, _ = hash_password(password, salt)
    return recalculated_hash == password_hash

def init_db():
    """Creates all required tables if they do not exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        salt TEXT NOT NULL,
        display_name TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        is_premium INTEGER DEFAULT 0
    )
    """)

    # 2. User Preferences Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_preferences (
        user_id INTEGER PRIMARY KEY,
        age_range TEXT DEFAULT '18-24',
        dietary_pref TEXT DEFAULT 'No Preference',
        allergies TEXT DEFAULT '',
        dislikes TEXT DEFAULT '',
        fav_cuisines TEXT DEFAULT 'Indian, South Indian',
        budget_limit REAL DEFAULT 250.0,
        wellness_goal TEXT DEFAULT 'Balanced energy and habit building',
        location_city TEXT DEFAULT 'Bengaluru',
        location_lat REAL DEFAULT 12.9716,
        location_lon REAL DEFAULT 77.5946,
        location_permission_granted INTEGER DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    # 3. Master Food Items Database
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS food_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        cuisine TEXT NOT NULL,
        calories REAL NOT NULL,
        protein REAL NOT NULL,
        carbs REAL NOT NULL,
        fats REAL NOT NULL,
        fiber REAL DEFAULT 0,
        default_portion TEXT DEFAULT '1 serving',
        estimated_price_inr REAL DEFAULT 80.0,
        mood_tags TEXT DEFAULT '',
        is_vegetarian INTEGER DEFAULT 1,
        is_vegan INTEGER DEFAULT 0,
        image_emoji TEXT DEFAULT '🥗'
    )
    """)

    # 4. User Food Diary Logs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS food_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        meal_type TEXT NOT NULL,
        food_name TEXT NOT NULL,
        quantity REAL DEFAULT 1.0,
        portion_unit TEXT DEFAULT 'serving',
        calories REAL NOT NULL,
        protein REAL NOT NULL,
        carbs REAL NOT NULL,
        fats REAL NOT NULL,
        fiber REAL DEFAULT 0,
        logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        image_path TEXT DEFAULT '',
        notes TEXT DEFAULT '',
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    # 5. Restaurants Directory
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restaurants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        cuisine TEXT NOT NULL,
        address TEXT NOT NULL,
        city TEXT NOT NULL,
        latitude REAL NOT NULL,
        longitude REAL NOT NULL,
        price_range TEXT DEFAULT '₹₹',
        avg_cost_for_two REAL DEFAULT 400.0,
        rating REAL DEFAULT 4.2,
        dietary_tags TEXT DEFAULT 'Vegetarian-friendly',
        popular_items_json TEXT DEFAULT '[]'
    )
    """)

    # 6. Restaurant Menu Items
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restaurant_menus (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurant_id INTEGER NOT NULL,
        item_name TEXT NOT NULL,
        price REAL NOT NULL,
        is_veg INTEGER DEFAULT 1,
        calories_approx REAL DEFAULT 300,
        description TEXT DEFAULT '',
        FOREIGN KEY (restaurant_id) REFERENCES restaurants(id) ON DELETE CASCADE
    )
    """)

    # 7. Lifestyle Logs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS lifestyle_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        log_date DATE NOT NULL,
        sleep_hours REAL DEFAULT 7.0,
        sleep_quality TEXT DEFAULT 'Good',
        water_ml REAL DEFAULT 1500,
        exercise_minutes INTEGER DEFAULT 20,
        exercise_type TEXT DEFAULT 'Walking',
        mood_rating INTEGER DEFAULT 4,
        habits_completed_json TEXT DEFAULT '[]',
        notes TEXT DEFAULT '',
        UNIQUE(user_id, log_date),
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    # 8. Virtual Companions
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS companions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE NOT NULL,
        character_type TEXT DEFAULT 'sproutley',
        name TEXT DEFAULT 'Sproutley',
        level INTEGER DEFAULT 1,
        xp INTEGER DEFAULT 0,
        current_accessory TEXT DEFAULT 'none',
        unlocked_accessories_json TEXT DEFAULT '["none"]',
        happiness_meter INTEGER DEFAULT 80,
        last_watered DATE,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    # 9. Nourish Garden Items
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS garden_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        item_key TEXT NOT NULL,
        item_name TEXT NOT NULL,
        item_type TEXT DEFAULT 'flora',
        stage INTEGER DEFAULT 1,
        unlocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        is_placed INTEGER DEFAULT 1,
        grid_position INTEGER DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    # 10. Food Passport Stamps
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS passport_stamps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        cuisine_id TEXT NOT NULL,
        cuisine_name TEXT NOT NULL,
        dish_name TEXT NOT NULL,
        restaurant_or_homemade TEXT DEFAULT 'Homemade',
        stamped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        notes TEXT DEFAULT '',
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    # 11. Smart Recipes (Fridge Detective)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recipes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        cuisine TEXT NOT NULL,
        prep_time_mins INTEGER DEFAULT 20,
        cost_estimate_inr REAL DEFAULT 70.0,
        ingredients_json TEXT NOT NULL,
        instructions_json TEXT NOT NULL,
        is_veg INTEGER DEFAULT 1,
        dietary_tags TEXT DEFAULT 'Gluten-Free Friendly',
        calorie_estimate REAL DEFAULT 350.0,
        swap_suggestion TEXT DEFAULT ''
    )
    """)

    # 12. Subscriptions
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE NOT NULL,
        plan_name TEXT DEFAULT 'Free',
        status TEXT DEFAULT 'active',
        starts_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        expires_at TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()

# ----------------- User & Authentication Functions -----------------

def create_user(username: str, email: str, password: str, display_name: str) -> Optional[int]:
    """Registers a new user and creates default companion, preferences and subscription."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        pw_hash, salt = hash_password(password)
        cursor.execute("""
            INSERT INTO users (username, email, password_hash, salt, display_name)
            VALUES (?, ?, ?, ?, ?)
        """, (username.strip().lower(), email.strip().lower(), pw_hash, salt, display_name.strip()))
        user_id = cursor.lastrowid

        # Initialize Default Preferences
        cursor.execute("""
            INSERT INTO user_preferences (user_id)
            VALUES (?)
        """, (user_id,))

        # Initialize Default Companion (Sproutley)
        cursor.execute("""
            INSERT INTO companions (user_id, character_type, name, level, xp, current_accessory, unlocked_accessories_json, happiness_meter)
            VALUES (?, 'sproutley', 'Sproutley', 1, 0, 'none', '["none"]', 85)
        """, (user_id,))

        # Initialize Starter Garden Item (Clover Patch)
        cursor.execute("""
            INSERT INTO garden_items (user_id, item_key, item_name, item_type, stage, is_placed, grid_position)
            VALUES (?, 'clover_patch', 'Lucky Clover Patch', 'flora', 1, 1, 1)
        """, (user_id,))

        # Initialize Subscription Record
        cursor.execute("""
            INSERT INTO subscriptions (user_id, plan_name, status)
            VALUES (?, 'Free Explorer', 'active')
        """, (user_id,))

        conn.commit()
        return user_id
    except sqlite3.IntegrityError:
        return None
    finally:
        conn.close()

def authenticate_user(username: str, password: str) -> Optional[Dict[str, Any]]:
    """Authenticates credentials and returns user dict if successful."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ? OR email = ?", (username.strip().lower(), username.strip().lower()))
    row = cursor.fetchone()
    conn.close()

    if row and verify_password(password, row["password_hash"], row["salt"]):
        return dict(row)
    return None

def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
    """Fetches user details by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email, display_name, created_at, is_premium FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def get_user_preferences(user_id: int) -> Dict[str, Any]:
    """Retrieves user onboarding and lifestyle preferences."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user_preferences WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    # Default fallback
    return {
        "user_id": user_id,
        "age_range": "18-24",
        "dietary_pref": "No Preference",
        "allergies": "",
        "dislikes": "",
        "fav_cuisines": "Indian, South Indian",
        "budget_limit": 250.0,
        "wellness_goal": "Balanced energy and habit building",
        "location_city": "Bengaluru",
        "location_lat": 12.9716,
        "location_lon": 77.5946,
        "location_permission_granted": 0
    }

def update_user_preferences(user_id: int, prefs: Dict[str, Any]) -> bool:
    """Updates user preferences safely."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO user_preferences (
            user_id, age_range, dietary_pref, allergies, dislikes, fav_cuisines,
            budget_limit, wellness_goal, location_city, location_lat, location_lon,
            location_permission_granted
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(user_id) DO UPDATE SET
            age_range = excluded.age_range,
            dietary_pref = excluded.dietary_pref,
            allergies = excluded.allergies,
            dislikes = excluded.dislikes,
            fav_cuisines = excluded.fav_cuisines,
            budget_limit = excluded.budget_limit,
            wellness_goal = excluded.wellness_goal,
            location_city = excluded.location_city,
            location_lat = excluded.location_lat,
            location_lon = excluded.location_lon,
            location_permission_granted = excluded.location_permission_granted
    """, (
        user_id,
        prefs.get("age_range", "18-24"),
        prefs.get("dietary_pref", "No Preference"),
        prefs.get("allergies", ""),
        prefs.get("dislikes", ""),
        prefs.get("fav_cuisines", "Indian"),
        float(prefs.get("budget_limit", 250.0)),
        prefs.get("wellness_goal", "Balanced routine"),
        prefs.get("location_city", "Bengaluru"),
        float(prefs.get("location_lat", 12.9716)),
        float(prefs.get("location_lon", 77.5946)),
        int(prefs.get("location_permission_granted", 0))
    ))
    conn.commit()
    conn.close()
    return True

# ----------------- Companion & Gamification Functions -----------------

def get_companion(user_id: int) -> Dict[str, Any]:
    """Retrieves companion status, level, and XP for a user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM companions WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        data = dict(row)
        try:
            data["unlocked_accessories"] = json.loads(data["unlocked_accessories_json"])
        except Exception:
            data["unlocked_accessories"] = ["none"]
        return data

    conn = get_connection()
    conn.execute("""
        INSERT INTO companions (user_id, character_type, name, level, xp, current_accessory, unlocked_accessories_json, happiness_meter)
        VALUES (?, 'sproutley', 'Sproutley', 1, 0, 'none', '["none"]', 85)
    """, (user_id,))
    conn.commit()
    conn.close()
    return {
        "character_type": "sproutley",
        "name": "Sproutley",
        "level": 1,
        "xp": 0,
        "current_accessory": "none",
        "unlocked_accessories": ["none"],
        "happiness_meter": 85
    }

def add_companion_xp(user_id: int, xp_amount: int) -> Dict[str, Any]:
    """
    Awards XP to user's companion, handles leveling up, and unlocks level rewards.
    Returns dict with {old_level, new_level, current_xp, leveled_up: bool, new_unlocks: list}.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM companions WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return {"leveled_up": False, "level": 1, "xp": 0}

    old_xp = row["xp"]
    old_level = row["level"]
    new_total_xp = old_xp + xp_amount
    new_level = (new_total_xp // XP_PER_LEVEL) + 1

    try:
        unlocked = json.loads(row["unlocked_accessories_json"])
    except Exception:
        unlocked = ["none"]

    new_unlocks = []
    from config import ACCESSORIES
    for acc in ACCESSORIES:
        if not acc.get("is_premium", False) and acc["unlock_level"] <= new_level and acc["id"] not in unlocked:
            unlocked.append(acc["id"])
            new_unlocks.append(acc["name"])

    new_happiness = min(100, row["happiness_meter"] + 5)

    cursor.execute("""
        UPDATE companions
        SET xp = ?, level = ?, unlocked_accessories_json = ?, happiness_meter = ?
        WHERE user_id = ?
    """, (new_total_xp, new_level, json.dumps(unlocked), new_happiness, user_id))

    conn.commit()
    conn.close()

    return {
        "old_level": old_level,
        "new_level": new_level,
        "current_xp": new_total_xp,
        "xp_in_level": new_total_xp % XP_PER_LEVEL,
        "leveled_up": (new_level > old_level),
        "new_unlocks": new_unlocks
    }

def update_companion_customization(user_id: int, name: str, character_type: str, accessory: str) -> bool:
    """Updates companion cosmetic settings."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE companions
        SET name = ?, character_type = ?, current_accessory = ?
        WHERE user_id = ?
    """, (name.strip(), character_type, accessory, user_id))
    conn.commit()
    conn.close()
    return True

# ----------------- Nourish Garden Functions -----------------

def get_user_garden_items(user_id: int) -> List[Dict[str, Any]]:
    """Returns all unlocked garden items for the user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM garden_items WHERE user_id = ? ORDER BY id ASC", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def unlock_garden_item(user_id: int, item_key: str, item_name: str, item_type: str) -> bool:
    """Adds a newly unlocked plant/decor to the user's garden."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM garden_items WHERE user_id = ? AND item_key = ?", (user_id, item_key))
    if cursor.fetchone():
        conn.close()
        return False

    cursor.execute("""
        INSERT INTO garden_items (user_id, item_key, item_name, item_type, stage, is_placed, grid_position)
        VALUES (?, ?, ?, ?, 1, 1, (SELECT COUNT(*) + 1 FROM garden_items WHERE user_id = ?))
    """, (user_id, item_key, item_name, item_type, user_id))
    conn.commit()
    conn.close()
    return True

# ----------------- Food Diary & Nutrition Logs -----------------

def add_food_log(user_id: int, meal_type: str, food_name: str, quantity: float, portion_unit: str,
                 calories: float, protein: float, carbs: float, fats: float, fiber: float = 0.0,
                 image_path: str = "", notes: str = "", logged_at: Optional[str] = None) -> int:
    """Inserts a new food diary entry and automatically rewards companion XP."""
    conn = get_connection()
    cursor = conn.cursor()

    if not logged_at:
        logged_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO food_logs (
            user_id, meal_type, food_name, quantity, portion_unit,
            calories, protein, carbs, fats, fiber, logged_at, image_path, notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id, meal_type, food_name, quantity, portion_unit,
        round(calories, 1), round(protein, 1), round(carbs, 1), round(fats, 1), round(fiber, 1),
        logged_at, image_path, notes
    ))
    log_id = cursor.lastrowid
    conn.commit()
    conn.close()

    from config import XP_ACTIONS
    xp_reward = XP_ACTIONS["photo_log_meal"] if image_path else XP_ACTIONS["log_meal"]
    add_companion_xp(user_id, xp_reward)

    return log_id

def get_food_logs_for_date(user_id: int, target_date: date) -> List[Dict[str, Any]]:
    """Fetches all meal logs for a specific calendar date."""
    conn = get_connection()
    cursor = conn.cursor()
    date_str = target_date.strftime("%Y-%m-%d")
    cursor.execute("""
        SELECT * FROM food_logs
        WHERE user_id = ? AND date(logged_at) = ?
        ORDER BY logged_at ASC
    """, (user_id, date_str))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_food_logs_range(user_id: int, start_date: date, end_date: date) -> List[Dict[str, Any]]:
    """Fetches meal logs within a given date range."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM food_logs
        WHERE user_id = ? AND date(logged_at) BETWEEN ? AND ?
        ORDER BY logged_at ASC
    """, (user_id, start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def delete_food_log(user_id: int, log_id: int) -> bool:
    """Deletes a food log entry ensuring it belongs to the user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM food_logs WHERE id = ? AND user_id = ?", (log_id, user_id))
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    return rows_affected > 0

def update_food_log(user_id: int, log_id: int, food_name: str, meal_type: str, quantity: float,
                    calories: float, protein: float, carbs: float, fats: float, fiber: float, notes: str) -> bool:
    """Updates an existing food log entry."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE food_logs
        SET food_name = ?, meal_type = ?, quantity = ?, calories = ?, protein = ?, carbs = ?, fats = ?, fiber = ?, notes = ?
        WHERE id = ? AND user_id = ?
    """, (food_name, meal_type, quantity, calories, protein, carbs, fats, fiber, notes, log_id, user_id))
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    return rows_affected > 0

# ----------------- Lifestyle Tracking -----------------

def get_lifestyle_log(user_id: int, target_date: date) -> Optional[Dict[str, Any]]:
    """Gets lifestyle record for a user on a given date."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM lifestyle_logs WHERE user_id = ? AND log_date = ?
    """, (user_id, target_date.strftime("%Y-%m-%d")))
    row = cursor.fetchone()
    conn.close()
    if row:
        data = dict(row)
        try:
            data["habits_completed"] = json.loads(data["habits_completed_json"])
        except Exception:
            data["habits_completed"] = []
        return data
    return None

def upsert_lifestyle_log(user_id: int, target_date: date, sleep_hours: float, sleep_quality: str,
                         water_ml: float, exercise_minutes: int, exercise_type: str,
                         mood_rating: int, habits_completed: List[str], notes: str = "") -> bool:
    """Inserts or updates the daily lifestyle log and awards XP."""
    conn = get_connection()
    cursor = conn.cursor()
    date_str = target_date.strftime("%Y-%m-%d")
    habits_json = json.dumps(habits_completed)

    cursor.execute("""
        INSERT INTO lifestyle_logs (
            user_id, log_date, sleep_hours, sleep_quality, water_ml,
            exercise_minutes, exercise_type, mood_rating, habits_completed_json, notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(user_id, log_date) DO UPDATE SET
            sleep_hours = excluded.sleep_hours,
            sleep_quality = excluded.sleep_quality,
            water_ml = excluded.water_ml,
            exercise_minutes = excluded.exercise_minutes,
            exercise_type = excluded.exercise_type,
            mood_rating = excluded.mood_rating,
            habits_completed_json = excluded.habits_completed_json,
            notes = excluded.notes
    """, (
        user_id, date_str, sleep_hours, sleep_quality, water_ml,
        exercise_minutes, exercise_type, mood_rating, habits_json, notes
    ))
    conn.commit()
    conn.close()

    from config import XP_ACTIONS
    add_companion_xp(user_id, XP_ACTIONS["log_lifestyle"])
    return True

def quick_add_water(user_id: int, target_date: date, amount_ml: float = 250.0) -> float:
    """Quickly increments today's water intake by amount_ml and awards small XP."""
    current = get_lifestyle_log(user_id, target_date)
    new_water = amount_ml
    if current:
        new_water = current["water_ml"] + amount_ml
        upsert_lifestyle_log(
            user_id=user_id,
            target_date=target_date,
            sleep_hours=current["sleep_hours"],
            sleep_quality=current["sleep_quality"],
            water_ml=new_water,
            exercise_minutes=current["exercise_minutes"],
            exercise_type=current["exercise_type"],
            mood_rating=current["mood_rating"],
            habits_completed=current["habits_completed"],
            notes=current["notes"]
        )
    else:
        upsert_lifestyle_log(
            user_id=user_id,
            target_date=target_date,
            sleep_hours=7.0,
            sleep_quality="Good",
            water_ml=new_water,
            exercise_minutes=0,
            exercise_type="Rest",
            mood_rating=4,
            habits_completed=[],
            notes="Hydrated"
        )

    from config import XP_ACTIONS
    add_companion_xp(user_id, XP_ACTIONS["log_water"])
    return new_water

def get_weekly_lifestyle_trends(user_id: int, days: int = 7) -> List[Dict[str, Any]]:
    """Retrieves lifestyle metrics for the last N days for Plotly visualisations."""
    conn = get_connection()
    cursor = conn.cursor()
    start_date = (date.today() - timedelta(days=days - 1)).strftime("%Y-%m-%d")
    cursor.execute("""
        SELECT * FROM lifestyle_logs
        WHERE user_id = ? AND log_date >= ?
        ORDER BY log_date ASC
    """, (user_id, start_date))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

# ----------------- Food Passport Functions -----------------

def get_passport_stamps(user_id: int) -> List[Dict[str, Any]]:
    """Returns all cuisine stamps collected by user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM passport_stamps
        WHERE user_id = ?
        ORDER BY stamped_at DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def add_passport_stamp(user_id: int, cuisine_id: str, cuisine_name: str, dish_name: str,
                       restaurant_or_homemade: str = "Homemade", notes: str = "") -> bool:
    """Adds a new stamp to the user's digital Food Passport and awards bonus XP."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO passport_stamps (user_id, cuisine_id, cuisine_name, dish_name, restaurant_or_homemade, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, cuisine_id, cuisine_name, dish_name.strip(), restaurant_or_homemade, notes))
    conn.commit()
    conn.close()

    from config import XP_ACTIONS
    add_companion_xp(user_id, XP_ACTIONS["passport_stamp"])
    return True

# ----------------- Food Database & Recommendation Queries -----------------

def get_all_food_items() -> List[Dict[str, Any]]:
    """Fetches all foods from reference database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM food_items ORDER BY name ASC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def search_food_items(query: str, dietary_pref: str = "No Preference", max_budget: Optional[float] = None) -> List[Dict[str, Any]]:
    """Searches food database matching name, category, or cuisine."""
    conn = get_connection()
    cursor = conn.cursor()
    sql = "SELECT * FROM food_items WHERE 1=1"
    params = []

    if query:
        sql += " AND (name LIKE ? OR category LIKE ? OR cuisine LIKE ?)"
        wild = f"%{query}%"
        params.extend([wild, wild, wild])

    if dietary_pref == "Vegetarian":
        sql += " AND is_vegetarian = 1"
    elif dietary_pref == "Vegan":
        sql += " AND is_vegan = 1"

    if max_budget is not None and max_budget > 0:
        sql += " AND estimated_price_inr <= ?"
        params.append(max_budget)

    sql += " ORDER BY name ASC LIMIT 30"
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_foods_by_mood(mood_key: str, dietary_pref: str = "No Preference", max_budget: Optional[float] = None) -> List[Dict[str, Any]]:
    """Retrieves wholesome meal recommendations matching a selected mood."""
    conn = get_connection()
    cursor = conn.cursor()
    sql = "SELECT * FROM food_items WHERE 1=1"
    params = []

    if mood_key != "surprise":
        sql += " AND (mood_tags LIKE ? OR category LIKE ?)"
        wild = f"%{mood_key}%"
        params.extend([wild, wild])

    if dietary_pref == "Vegetarian":
        sql += " AND is_vegetarian = 1"
    elif dietary_pref == "Vegan":
        sql += " AND is_vegan = 1"

    if max_budget and max_budget > 0:
        sql += " AND estimated_price_inr <= ?"
        params.append(max_budget)

    sql += " ORDER BY RANDOM() LIMIT 8"
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_budget_meals(budget_inr: float, dietary_pref: str = "No Preference") -> List[Dict[str, Any]]:
    """Fetches high-value meals strictly within budget limit."""
    conn = get_connection()
    cursor = conn.cursor()
    sql = "SELECT * FROM food_items WHERE estimated_price_inr <= ?"
    params = [budget_inr]

    if dietary_pref == "Vegetarian":
        sql += " AND is_vegetarian = 1"
    elif dietary_pref == "Vegan":
        sql += " AND is_vegan = 1"

    sql += " ORDER BY estimated_price_inr ASC, protein DESC LIMIT 12"
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

# ----------------- Restaurant Queries -----------------

def get_restaurants(city: Optional[str] = None, dietary_filter: Optional[str] = None, max_cost: Optional[float] = None) -> List[Dict[str, Any]]:
    """Returns restaurants matching city, budget and dietary filters."""
    conn = get_connection()
    cursor = conn.cursor()
    sql = "SELECT * FROM restaurants WHERE 1=1"
    params = []

    if city:
        sql += " AND city LIKE ?"
        params.append(f"%{city}%")

    if dietary_filter and dietary_filter != "All":
        sql += " AND dietary_tags LIKE ?"
        params.append(f"%{dietary_filter}%")

    if max_cost and max_cost > 0:
        sql += " AND (avg_cost_for_two / 2.0) <= ?"
        params.append(max_cost)

    sql += " ORDER BY rating DESC LIMIT 25"
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()

    result = []
    for r in rows:
        item = dict(r)
        try:
            item["popular_items"] = json.loads(item["popular_items_json"])
        except Exception:
            item["popular_items"] = []
        result.append(item)
    return result

def get_restaurant_menu(restaurant_id: int) -> List[Dict[str, Any]]:
    """Fetches verified menu items for a specific restaurant."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM restaurant_menus WHERE restaurant_id = ? ORDER BY price ASC", (restaurant_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

# ----------------- Recipes (Fridge Detective) -----------------

def get_all_recipes() -> List[Dict[str, Any]]:
    """Returns all recipes for fridge matching."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM recipes ORDER BY title ASC")
    rows = cursor.fetchall()
    conn.close()

    result = []
    for r in rows:
        item = dict(r)
        try:
            item["ingredients"] = json.loads(item["ingredients_json"])
            item["instructions"] = json.loads(item["instructions_json"])
        except Exception:
            item["ingredients"] = []
            item["instructions"] = []
        result.append(item)
    return result

# ----------------- Premium Simulation -----------------

def set_user_premium(user_id: int, is_premium: bool = True, plan_name: str = "Nourish Flora Plus") -> bool:
    """Simulates upgrading or downgrading user membership."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET is_premium = ? WHERE id = ?", (1 if is_premium else 0, user_id))
    expires = (datetime.now() + timedelta(days=365)).strftime("%Y-%m-%d %H:%M:%S") if is_premium else None
    cursor.execute("""
        INSERT INTO subscriptions (user_id, plan_name, status, expires_at)
        VALUES (?, ?, 'active', ?)
        ON CONFLICT(user_id) DO UPDATE SET
            plan_name = excluded.plan_name,
            status = 'active',
            expires_at = excluded.expires_at
    """, (user_id, plan_name, expires))
    conn.commit()
    conn.close()
    return True
