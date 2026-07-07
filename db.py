"""
db.py
------
Handles all SQLite database operations for the Homestay Dashboard.
Tables:
    homestays  -> all listed properties (seed data + owner-added)
    owners     -> owner registration details
    bookings   -> guest bookings + reviews
    users      -> login accounts for guests and owners
"""

import sqlite3
import os
import hashlib
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "homestay.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.strip().encode()).hexdigest()


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS owners (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            location TEXT NOT NULL,
            mobile TEXT NOT NULL,
            details TEXT,
            created_at TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS homestays (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            state TEXT NOT NULL,
            location TEXT NOT NULL,
            price INTEGER NOT NULL,
            description TEXT,
            image_url TEXT,
            local_images TEXT,
            owner_id INTEGER,
            amenities TEXT,
            created_at TEXT,
            FOREIGN KEY (owner_id) REFERENCES owners (id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            homestay_id INTEGER NOT NULL,
            guest_name TEXT NOT NULL,
            mobile TEXT NOT NULL,
            checkin TEXT NOT NULL,
            checkout TEXT NOT NULL,
            rating INTEGER,
            review TEXT,
            created_at TEXT,
            FOREIGN KEY (homestay_id) REFERENCES homestays (id)
        )
    """)

    # Users table for login system
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('guest', 'owner')),
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


# ---------------- User Auth ----------------

def register_user(full_name: str, email: str, password: str, role: str):
    """Register a new user. Returns (True, user_id) or (False, error_message)."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE email = ?", (email.strip().lower(),))
    if cur.fetchone():
        conn.close()
        return False, "An account with this email already exists."
    try:
        cur.execute("""
            INSERT INTO users (full_name, email, password_hash, role, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            full_name.strip(),
            email.strip().lower(),
            _hash_password(password),
            role,
            datetime.now().isoformat()
        ))
        conn.commit()
        user_id = cur.lastrowid
        conn.close()
        return True, user_id
    except Exception as e:
        conn.close()
        return False, str(e)


def login_user(email: str, password: str, role: str):
    """Validate credentials. Returns (True, user_row) or (False, error_message)."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE email = ? AND role = ?",
        (email.strip().lower(), role)
    )
    user = cur.fetchone()
    conn.close()
    if not user:
        return False, "No account found with this email for the selected role."
    if user["password_hash"] != _hash_password(password):
        return False, "Incorrect password. Please try again."
    return True, user


def get_user_by_email(email: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email = ?", (email.strip().lower(),))
    row = cur.fetchone()
    conn.close()
    return row



def seed_if_empty(sample_data):
    """Insert sample homestays only if the table is currently empty."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) as c FROM homestays")
    count = cur.fetchone()["c"]
    if count == 0:
        for item in sample_data:
            cur.execute("""
                INSERT INTO homestays (name, state, location, price, description, image_url,
                                        local_images, owner_id, amenities, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item["name"], item["state"], item["location"], item["price"],
                item["description"], item["image_url"], None, None,
                item["amenities"], datetime.now().isoformat()
            ))
        conn.commit()
    conn.close()


# ---------------- Homestays ----------------

def get_all_homestays(search_state=None, search_text=None):
    conn = get_connection()
    cur = conn.cursor()
    query = "SELECT * FROM homestays WHERE 1=1"
    params = []
    if search_state and search_state != "All States":
        query += " AND state = ?"
        params.append(search_state)
    if search_text:
        query += " AND (name LIKE ? OR location LIKE ?)"
        params.append(f"%{search_text}%")
        params.append(f"%{search_text}%")
    query += " ORDER BY id DESC"
    cur.execute(query, params)
    rows = cur.fetchall()
    conn.close()
    return rows


def get_homestay(homestay_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM homestays WHERE id = ?", (homestay_id,))
    row = cur.fetchone()
    conn.close()
    return row


def get_all_states():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT state FROM homestays ORDER BY state")
    rows = [r["state"] for r in cur.fetchall()]
    conn.close()
    return rows


def add_homestay(name, state, location, price, description, image_url, local_images, owner_id, amenities):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO homestays (name, state, location, price, description, image_url,
                                local_images, owner_id, amenities, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, state, location, price, description, image_url, local_images,
          owner_id, amenities, datetime.now().isoformat()))
    conn.commit()
    conn.close()


# ---------------- Owners ----------------

def add_owner(name, location, mobile, details):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO owners (name, location, mobile, details, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (name, location, mobile, details, datetime.now().isoformat()))
    owner_id = cur.lastrowid
    conn.commit()
    conn.close()
    return owner_id


def get_owner_homestays(owner_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM homestays WHERE owner_id = ? ORDER BY id DESC", (owner_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


def get_all_owner_listings():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT h.*, o.name as owner_name, o.mobile as owner_mobile
        FROM homestays h JOIN owners o ON h.owner_id = o.id
        ORDER BY h.id DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


# ---------------- Bookings ----------------

def add_booking(homestay_id, guest_name, mobile, checkin, checkout, rating, review):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO bookings (homestay_id, guest_name, mobile, checkin, checkout, rating, review, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (homestay_id, guest_name, mobile, checkin, checkout, rating, review, datetime.now().isoformat()))
    conn.commit()
    conn.close()


def get_bookings_for_homestay(homestay_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM bookings WHERE homestay_id = ? ORDER BY id DESC", (homestay_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


def get_average_rating(homestay_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT AVG(rating) as avg_r, COUNT(*) as cnt FROM bookings WHERE homestay_id = ? AND rating IS NOT NULL", (homestay_id,))
    row = cur.fetchone()
    conn.close()
    if row and row["avg_r"]:
        return round(row["avg_r"], 1), row["cnt"]
    return None, 0


def get_all_bookings():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT b.*, h.name as homestay_name, h.price as homestay_price
        FROM bookings b JOIN homestays h ON b.homestay_id = h.id
        ORDER BY b.id DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


def update_homestay(homestay_id, name, state, location, price, description, amenities):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE homestays
        SET name = ?, state = ?, location = ?, price = ?, description = ?, amenities = ?
        WHERE id = ?
    """, (name, state, location, price, description, amenities, homestay_id))
    conn.commit()
    conn.close()


def get_homestays_by_owner_mobile(mobile):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT h.* FROM homestays h
        JOIN owners o ON h.owner_id = o.id
        WHERE o.mobile = ?
        ORDER BY h.id DESC
    """, (mobile.strip(),))
    rows = cur.fetchall()
    conn.close()
    return rows



