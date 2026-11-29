# Locked In Escape Rooms

Website for Locked In Escape Rooms. It's a single-page site (`index.html`) with a tiny Python server, so you don't need to install anything except Python 3.

## Run it locally

1. Install **Python 3** if you don't have it: https://www.python.org/downloads/ (on Windows, tick "Add Python to PATH").
2. Clone the repo and start the server:

   ```bash
   git clone https://github.com/RanimAlyaseen/locked-in-escape-rooms.git
   cd locked-in-escape-rooms
   python server.py        # Mac/Linux: python3 server.py
   ```

3. Open **http://localhost:8000** in your browser. Press `Ctrl+C` in the terminal to stop.

> An internet connection is needed: Tailwind CSS, Google Fonts and the QR code library load from CDNs.

## Features

- 3 languages: Turkish (TR), English (EN), Arabic (full RTL layout)
- Room comparison (Lab 15 vs. The Volt) with age and group-size rules
- Animated night-vision camera feed with 3 channels and a sound toggle
- Game rules and a "No Surprises" transparency section
- Online booking with double-booking protection, a scannable QR pass and PNG download
- "My QR Pass" drawer in the navbar, with 48h cancel and reschedule
- Social media icons (Instagram, TikTok, YouTube, WhatsApp), ready to link
- Staff and client demo settings panel in the footer

## Note on bookings data

Bookings, blocked slots and admin settings are saved in your browser's `localStorage`. They are **not shared** between team members or browsers. Everyone sees their own demo data. To reset it, clear the site data for `localhost:8000` in your browser.

## Updating the site

```bash
git pull                 # get the latest changes
# edit index.html
git add .
git commit -m "Describe your change"
git push
```
