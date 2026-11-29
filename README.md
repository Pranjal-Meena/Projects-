# 🌱 NOURISH — Personalised Nutrition & Lifestyle Companion

> **Tagline:** *Eat well. Explore more. Grow a little.*

**Nourish** is a friendly, non-judgmental nutrition and lifestyle web application designed with a clean, beginner-friendly architecture. It helps students and wellness seekers discover balanced meals, track daily routines, scan food photos for exact macronutrients, and nurture a virtual companion and greenhouse garden.

---

## 🎨 Design System
- **Colors:** Calming Sage Green (`#588157`), Warm Cream (`#FAF7F2`), and Soft Sunshine Yellow (`#FEF08A`).
- **Aesthetic:** Rounded startup-style cards, modern typography (Plus Jakarta Sans), and smooth interactive widgets.
- **Mascot:** **Sproutley the Seedling** (plus Berry, Boba, and Fern) who reacts to your healthy habits with advice and leveling XP.

---

## ✨ Key Features

1. **Personalised Profile & Auth**
   - User registration and login with secure PBKDF2-HMAC-SHA256 password hashing.
   - 1-Click Guest Demo Login for instant presentation evaluations.
   - Dietary preferences (Vegetarian, Vegan, High-Protein, etc.), allergies, and budget limits.

2. **📸 Photo Food Vision & Macro Scanner**
   - Scans food pictures (via file upload, camera, or 1-click sample meals).
   - Computes **Exact Macronutrient Quantities**:
     - ⚡ **Calories** (kcal)
     - 🥩 **Protein** (grams)
     - 🍞 **Carbohydrates** (grams)
     - 🥑 **Fats** (grams)
     - 🌾 **Fiber** (grams)
   - Dynamic portion adjustment slider (0.5x to 2.5x).
   - 1-click logging to diary with **+35 XP reward**.

3. **🥗 Mindful Food Diary**
   - Daily logs for Breakfast, Lunch, Dinner, and Snacks.
   - Interactive Plotly Donut Chart of Macronutrient splits (% Protein, Carbs, Fats).
   - 7-day stacked bar trends of daily nutrient grams.

4. **💭 Mood-to-Meal Engine**
   - Select your emotional state or craving: Comforting, Refreshing, Sweet, Filling, Light, or Surprise.
   - Recommends wholesome meals that match your budget and dietary preferences.

5. **🍜 Neighborhood Restaurant Discovery**
   - Interactive map featuring verified campus dining spots across major student hubs (Bengaluru, Delhi NCR, Mumbai, Pune, etc.).
   - Verified menus with exact prices in ₹ and estimated calories.

6. **🔄 Smart Food Swaps ("Make My Meal Better")**
   - Positive, additive nutrition upgrades without moralizing food as "good" or "bad".

7. **🌱 Virtual Companion & Outfits**
   - Customise your companion, earn XP, and unlock outfits (Sun Hat, Cozy Scarf, Explorer Specs).

8. **🌺 The Nourish Garden**
   - Virtual greenhouse where plants (sunflowers, lavender, clover) bloom as you maintain healthy habits.

9. **🛂 Digital Food Passport**
   - Collect digital travel stamps for trying different world and regional cuisines.

10. **🪙 Student Budget Mode**
    - Filter healthy meals under ₹100, ₹200, or ₹300 with protein-per-rupee value metrics.

11. **🧑‍🍳 Fridge Detective**
    - Zero-waste recipe matcher from leftover ingredients in your pantry.

12. **🏃 Lifestyle Tracker**
    - Log sleep, movement, water (+250ml quick-sip button), and view weekly Plotly trendlines.

13. **🎲 Mystery Meal Wheel**
    - Fun animated random meal roulette for indecisive study days.

14. **🌟 Flora Plus VIP (Simulation)**
    - VIP perks, exclusive golden crowns, and downloadable CSV progress reports.

---

## 🚀 How to Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run automated tests (100% pass)
python -m unittest tests/test_nourish.py

# 3. Launch application
streamlit run app.py
```

---

## 🌐 How to Deploy to Streamlit Community Cloud (Free Public URL)

To get a public, shareable link (e.g. `https://nourish-lifestyle.streamlit.app`):

1. **Push to GitHub**:
   - Create a new free repository on [GitHub](https://github.com/new) named `nourish`.
   - Upload this project folder (`app.py`, `config.py`, `database.py`, `requirements.txt`, `modules/`, `utils/`, `tests/`).
2. **Deploy on Streamlit Cloud**:
   - Visit [share.streamlit.io](https://share.streamlit.io).
   - Sign in with GitHub and click **"New app"**.
   - Select your repository (`nourish`), branch (`main`), and set Main file path to `app.py`.
   - Click **Deploy**!
3. **Share Your Link**:
   - Streamlit will generate a live URL that you can open on any mobile phone, tablet, or laptop!
