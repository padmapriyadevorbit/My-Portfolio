# Sripadma Priya — Generative AI Engineer Portfolio

A premium, futuristic, fully responsive single-page portfolio website featuring:

- Real-time **Three.js** particle background (crimson / white / cyan / blue particles with animated connection lines, mouse parallax and floating wireframe geometry)
- Futuristic **Generative AI animated aura** around the profile photo — glowing rings, floating technical keywords (GENATIVE AI, LLMs, RAG, AI AGENTS…) and digital connection lines, positioned so they never cover the face
- Masked line-by-line hero name reveal, animated typing effect, GSAP + ScrollTrigger scroll reveals, Lenis momentum smooth scrolling
- **Circular profile frame with rotating AI rings**, 3D mouse tilt and crimson glow
- Separate **Education** (High School → HSC → Undergraduate) and **Internship Experience** vertical timelines with numbered cards
- Exactly three projects with their real images, eight certification cards, embedded PDF resume viewer (zoom + page navigation via the browser viewer)
- Working contact form — messages are validated and stored in a local SQLite database, with a `mailto:` fallback so visitors can always reach you
- Subtle screening/scan effect on hover for project media (never applied to the profile photo's face)
- Reduced-motion accessibility support, lazy-loaded images, mobile-first responsive layout

## Project structure

```
Sripadma-Portfolio/
├── app.py                  # Flask app: serves the site + /api/contact
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html          # the whole single-page portfolio
├── static/
│   ├── css/style.css       # theme, glassmorphism, neon glow, responsive rules
│   ├── js/main.js          # typing, nav, GSAP reveals, tilt, form handling
│   ├── js/three-scene.js   # Three.js particle field + floating geometry
│   ├── images/
│   │   ├── profile.jpg             # your original profile photograph
│   │   ├── disaster-response.jpg   # AI-Based Smart Disaster Response System
│   │   ├── eye-gesture.jpg         # Cursor Movement by Eye Gesture
│   │   └── hand-gesture.jpg        # AI-Based Hand Gesture Recognition Game
│   └── documents/
│       └── resume.pdf      # your resume (opens in the browser PDF viewer)
```

## Setup instructions

1. **Install Python 3.9+** (https://www.python.org/downloads/).
2. Open a terminal in this folder and create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the site:

   ```bash
   python app.py
   ```

5. Open **http://127.0.0.1:5000** in your browser.

> The Three.js / GSAP / Lenis / Font Awesome libraries and Google Fonts load from
> public CDNs, so the first load needs an internet connection.

## Contact form

- Messages are validated on both the client and the server.
- Valid messages are stored in `messages.db` (SQLite) — view them any time with any SQLite browser.
- No email service is configured, so if the backend is unreachable the form honestly
  falls back to opening the visitor's email app with the message pre-filled to
  `padmapriya1718@gmail.com`.

## Customisation

- **Text / content** — edit `templates/index.html` (all copy lives in the markup).
- **Colours / theme** — edit the CSS variables at the top of `static/css/style.css`
  (`--crimson`, `--cyan`, `--blue`, `--purple`, `--bg`…).
- **Typing phrases** — edit the `phrases` array in `static/js/main.js`.
- **Particle density** — adjust `COUNT` in `static/js/three-scene.js`.
- **Replace images / resume** — swap the files in `static/images/` and `static/documents/`
  keeping the same file names.

## Tech stack

HTML5, CSS3, vanilla JavaScript, Three.js (r128), GSAP 3 + ScrollTrigger, Lenis, Font Awesome 6, Google Fonts (Unbounded, Manrope, JetBrains Mono), Flask + SQLite.

## Links used in the site

- LinkedIn: https://www.linkedin.com/in/sripadma-priya-s-5b318036b
- GitHub: https://github.com/search?q=padmapriyadev&type=users *(search link as provided — not a verified direct profile URL)*
- Email: padmapriya1718@gmail.com

---

© Sripadma Priya S. All rights reserved.
