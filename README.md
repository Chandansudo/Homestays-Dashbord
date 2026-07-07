# 🏡 Desi Homestays — India Homestay Dashboard

A colourful, two-in-one Streamlit dashboard for **booking homestays** and **listing homestays as an owner**, focused entirely on stays within India.

## ✨ Features

### 🏠 Home Rental (Guest side)
- Browse homestays pulled from a seeded sample dataset (12 real Indian destinations: Goa, Kerala, Manali, Udaipur, Rishikesh, Coorg, Darjeeling, Andaman, Ladakh, Puducherry, Ooty, Shimla) **plus** any homestays owners add live.
- Search by name/location and filter by state.
- Colourful homestay cards with photo, price, amenities and live average star rating.
- In-dashboard booking form: Name, Mobile Number, Check-in date, Check-out date, Star rating, Review/special request.
- See all guest reviews for a homestay.

### 🔑 Owner Portal
- Registration form for owners: Name, Location, Mobile Number, Home Photos (multi-upload), Homestay name, Price, Amenities, and Description.
- Uploaded photos are saved locally in the `uploads/` folder and shown on the listing.
- Newly registered homestays instantly appear in the Home Rental tab for guests to book.
- View of all owner-submitted homestays with owner contact details.

All data (bookings, owners, homestays) is stored persistently in a local **SQLite** database file (`homestay.db`), which is created automatically the first time you run the app.

## 📁 Project Structure

```
homestay_dashboard/
├── app.py              # Main Streamlit app (UI + navigation)
├── db.py                # SQLite database layer (all queries)
├── seed_data.py          # Sample homestay data (12 Indian destinations)
├── requirements.txt      # Python dependencies
├── uploads/               # Owner-uploaded home photos get saved here
└── README.md              # This file
```

## 🚀 How to Run in VS Code

1. **Open the folder** `homestay_dashboard` in VS Code (`File > Open Folder`).

2. **Open a terminal** in VS Code (`` Ctrl+` `` / `` Cmd+` ``).

3. **(Recommended) Create a virtual environment:**
   ```bash
   python -m venv venv
   ```
   Activate it:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the app:**
   ```bash
   streamlit run app.py
   ```

6. Your browser will automatically open `http://localhost:8501` with the dashboard running. If it doesn't open automatically, click the link shown in the terminal.

## 🗑️ Resetting the Data

If you want to start fresh (clear all bookings/owner listings and reset to just the sample homestays), simply delete the `homestay.db` file and restart the app — it will be recreated automatically with the seed data.

## 🎨 Design Notes

- Colour palette: deep indigo, marigold yellow, and rani pink — inspired by Indian textiles and travel branding.
- Fonts: Poppins (headings) + Nunito (body) via Google Fonts.
- Fully custom CSS injected into Streamlit for cards, buttons, badges and the sidebar.

## 🔧 Tech Stack

- **Python 3.9+**
- **Streamlit** — UI framework
- **SQLite3** (built into Python) — data storage
