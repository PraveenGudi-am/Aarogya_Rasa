# Aarogya Rasa — Premium Vegetarian & Vegan Dining Website

Welcome to the official repository for **Aarogya Rasa**, a premium web platform showcasing a curated, high-end pure vegetarian and vegan culinary experience. 

---

## 🍽️ About Aarogya Rasa

In Sanskrit, **Aarogya** (आरोग्य) signifies "health" or "complete wellness," while **Rasa** (रस) represents "essence," "flavor," or "aesthetic taste." Aarogya Rasa represents the harmony of these two concepts: a fine-dining experience where food is both profoundly nourishing and culinarily outstanding. 

The restaurant's design and theme pay homage to its heritage, incorporating a subtle tricolor motif inspired by the Indian flag:
- **Saffron** (representing courage, sacrifice, and the sunrise)
- **White** (representing purity, peace, and truth)
- **Green** (representing vitality, health, and growth)

---

## ✨ Features

- **Curated Global Menu**: Presents 60 signature plant-based masterpieces inspired by the menus of the world's most famous Michelin-starred and top-rated vegetarian restaurants (e.g., *Eleven Madison Park* in New York, *Fu He Hui* in Shanghai, *AVATARA* in Dubai, and *Joia* in Milan).
- **Elegant & Modern Design**: Crafted with custom vanilla CSS featuring glassmorphism elements, smooth hover effects, border gradient animations, and custom fonts (*Outfit* and *Inter*) from Google Fonts.
- **Dynamic Content Loading**: The menu page reads dishes dynamically from a structured JSON dataset, facilitating easy menu management and price updates.
- **Responsive Layout**: Designed with CSS Grid and Flexbox to ensure visual excellence across all devices (desktops, tablets, and smartphones).
- **Subtle Background Art**: Uses a premium background image (`bg.png`) featuring traditional Indian state arts to create a warm, authentic atmosphere.

---

## 🛠️ Technology Stack

- **Backend**: Python 3 (using the lightweight [Flask](https://flask.palletsprojects.com/) framework)
- **Frontend**: Semantic HTML5, Vanilla CSS3 (Custom Properties, Keyframe Animations)
- **Templates**: Jinja2 (Flask's template rendering engine)
- **Data Store**: JSON (`menu_data.json`)

---

## 📂 Project Structure

Below is the directory layout of the project, including links to the key files:

- [app.py](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/app.py) — The main Flask backend application serving routes and rendering HTML templates.
- [menu_data.json](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/menu_data.json) — Structured database storing all menu items grouped by course (Appetizers, Soups & Salads, Main Courses, Desserts) with their price and restaurant origin.
- [static/css/style.css](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/static/css/style.css) — Custom stylesheet outlining our global design system, tricolor palettes, and responsive grids.
- [static/images/bg.png](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/static/images/bg.png) — Traditional background illustration blended with the webpage layout.
- **templates/** — Jinja2 HTML templates for each page layout:
  - [base.html](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/templates/base.html) — Core layout wrapper containing the navigation, footer, meta details, and viewport definitions.
  - [index.html](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/templates/index.html) — Homepage with the hero introduction and philosophical pillars.
  - [menu.html](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/templates/menu.html) — Curated Menu viewer rendering items from the JSON database.
  - [about.html](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/templates/about.html) — Narrative explaining the history, Sanskrit origins, and philosophy of Aarogya Rasa.
  - [contact.html](file:///c:/Praveen/Technical/Antigravity/Restaurant_website/templates/contact.html) — Contact details, opening hours, and table reservation interface.

---

## 🚀 Getting Started

To run Aarogya Rasa locally on your machine, follow these instructions:

### Prerequisites

Make sure you have **Python 3.x** installed. You can check your version using:
```bash
python --version
```

### Installation

1. Navigate to the project root directory:
   ```bash
   cd c:/Praveen/Technical/Antigravity/Restaurant_website
   ```

2. (Optional but recommended) Create and activate a virtual environment:
   - **On Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **On macOS/Linux**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. Install the required dependencies (Flask):
   ```bash
   pip install flask
   ```

### Running the Server

Start the Flask development server:
```bash
python app.py
```

By default, the server runs on debug mode at [http://127.0.0.1:5000](http://127.0.0.1:5000). Open this address in your web browser to view the live site.

---

## 🔮 Future Enhancements

- **Real-time Online Booking**: Integrate a database (e.g., SQLite or PostgreSQL) to store, validate, and manage live table reservations.
- **Interactive Menu Search**: Implement client-side JavaScript filtering to let customers search by dish name, allergen constraints (e.g., gluten-free, nut-free), or specific restaurant inspiration.
- **User Reviews & Feedbacks**: Enable diners to submit reviews and view testimonials from other food connoisseurs.
- **Localization**: Add multilingual support (e.g., English and Sanskrit/Hindi translation options).
