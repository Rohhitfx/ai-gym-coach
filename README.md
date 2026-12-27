# 🏋️‍♂️ AI Gym Trainer

![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.54.0-FF4B4B?logo=streamlit&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Pose%20Landmarker-0097A7?logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Headless-5C3EE8?logo=opencv&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-AI%20Voice%20Coach-F55036)
![License](https://img.shields.io/badge/License-MIT-f5a623)

**Real-time AI-powered gym form coach** built with **Streamlit**, **MediaPipe Pose Landmarker**, **OpenCV**, **WebRTC**, **Groq LLM**, and **gTTS**. Get live skeleton tracking, automatic rep & set counting, proactive voice coaching cues, SQLite workout persistence, and an interactive **Workout Analytics Dashboard**.

🌐 **Live App (Railway):** [https://ai-gym-coach-rohhitfx-production.up.railway.app](https://ai-gym-coach-rohhitfx-production.up.railway.app) · **Backup (Streamlit Cloud):** [https://ai-gym-coach-rohhitfx.streamlit.app](https://ai-gym-coach-rohhitfx.streamlit.app)

---

## ✨ Features

- **Real-Time Pose Detection & Overlay** — Tracks 33 body landmarks in the browser via `streamlit-webrtc` and MediaPipe Pose Landmarker (`pose_landmarker_full.task`, auto-downloaded on first run).
- **Automatic Rep & Set Counting** — Tracks reps, active set reps, sets completed, and live **Session Goal** progress bar in the sidebar.
- **Proactive AI Voice Coach (Groq + gTTS)** — Generates crisp, energetic coaching cues with `openai/gpt-oss-20b` (fallback to `openai/gpt-oss-120b`, override via `GROQ_MODEL`) and speaks them via gTTS. Audio cues play once per event without repeating on reruns.
- **Graceful Degradation** — Works fully for computer-vision tracking even without a `GROQ_API_KEY`; displays a clear sidebar caption when voice AI is disabled.
- **Multi-User SQLite Persistence** — Lightweight local SQLite database tracks daily aggregated reps, sets, and integer duration per user with a **Switch User / Logout** button.
- **Workout Analytics Dashboard** —
  - KPI Cards: **Total Reps**, **Total Sets**, **Est. Calories**, **Active Streak**
  - **Reps by Exercise** bar chart
  - **Daily Reps Trend** line chart
  - Exercise filter and **CSV export**
- **High-Contrast Dark Theme** — Custom amber-accented dark UI (`#0A0D14` / `#111520` / `#f5a623` / `#f8fafc`).

---

## 💪 Supported Exercises & Tracked Metrics

| Exercise | Tracked Angle / Primary Metric | Form Status Checks | Est. kcal / Rep |
| :--- | :--- | :--- | :---: |
| **Squats** | Knee Angle, Back Angle | Depth Status (`TOO HIGH`, etc.) | 0.32 |
| **Push-ups** | Elbow Angle | Body Alignment, Hip Position (`SAGGING` / `PIKED UP`) | 0.29 |
| **Biceps Curls (Dumbbell)** | Elbow Angle | Shoulder Stability, Swing Detection | 0.14 |
| **Shoulder Press** | Elbow Angle | Arm Extension, Back Arch | 0.20 |
| **Lunges** | Front Knee Angle, Torso Angle | Balance Status (`OFF BALANCE`, etc.) | 0.30 |

---

## 🛠️ Tech Stack

- **Frontend / Web App:** Streamlit (`streamlit-webrtc`), custom dark CSS
- **Computer Vision:** MediaPipe Pose Landmarker, OpenCV (`opencv-python-headless`), NumPy (`<2`)
- **AI Voice Coaching:** Groq API (`openai/gpt-oss-20b` / `openai/gpt-oss-120b`), gTTS
- **Analytics & Storage:** SQLite3, Pandas, PyArrow (`<26.0.0`)
- **Landing Page:** HTML5, CSS3 (`LandingPage/`)

---

## 📂 Project Structure

```text
ai-gym-coach/
├── .streamlit/
│   └── config.toml                 # Dark theme configuration
├── .python-version                 # Python 3.11 pin for Streamlit Cloud
├── packages.txt                    # System libraries for OpenCV/MediaPipe
├── requirements.txt                # Pinned Python dependencies
├── LandingPage/                    # Static marketing landing page
│   ├── index.html
│   ├── style.css
│   ├── fonts/
│   ├── IMGs/
│   └── videos/
└── Main App/
    ├── main.py                     # Streamlit entry point
    ├── core/
    │   └── base_exercise.py
    ├── detectors/                  # Exercise-specific rep & form detectors
    │   ├── biceps_curl.py
    │   ├── lunges.py
    │   ├── pushup.py
    │   ├── shoulder_press.py
    │   └── squat.py
    ├── ml_models/                  # pose_landmarker_full.task auto-downloaded here
    ├── services/
    │   ├── auth/login_wall.py
    │   ├── coaching/
    │   │   ├── llm.py              # Groq LLM Coach (with fallback)
    │   │   ├── tts.py              # gTTS text-to-speech
    │   │   └── voice_pipeline.py   # Non-fatal event -> voice pipeline
    │   ├── config/workout_config.py
    │   ├── persistence/exercise_repository.py
    │   ├── state/session_defaults.py
    │   ├── tracking/
    │   │   ├── analytics.py        # KPIs, streaks, charts, CSV export
    │   │   └── metrics.py          # Live WebRTC metrics sync
    │   ├── ui/style_loader.py      # File-relative CSS/font loader
    │   └── vision/exercise_video_processor.py
    ├── static/
    │   ├── AdobeClean.otf
    │   └── style.css               # High-contrast dark theme overrides
    └── tutorial-info/
```

---

## 🚀 Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/Rohhitfx/ai-gym-coach.git
   cd ai-gym-coach
   ```

2. **Create a Python 3.11 virtual environment and install dependencies**
   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate   # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure Groq API key (optional, enables AI voice coaching)**
   Create `.streamlit/secrets.toml` (git-ignored):
   ```toml
   GROQ_API_KEY = "gsk_your_api_key_here"
   # Optional override:
   # GROQ_MODEL = "openai/gpt-oss-20b"
   ```

4. **Start the app**
   ```bash
   streamlit run "Main App/main.py"
   ```
   On first workout start, `pose_landmarker_full.task` is automatically downloaded to `Main App/ml_models/`.

---

## ☁️ Deploy on Streamlit Community Cloud

1. Push this repository to GitHub (keep `requirements.txt`, `packages.txt`, and `.python-version` at the **repo root**).
2. Open [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select repository `Rohhitfx/ai-gym-coach`, branch `main`, and Main file path `Main App/main.py`.
4. Under **Advanced settings**, choose Python version **`3.11`**.
5. In **App settings → Secrets**, add:
   ```toml
   GROQ_API_KEY = "gsk_your_api_key_here"
   ```
6. Deploy and allow camera access when starting a workout.

---

## 👤 Author

**Rohit Kailas Lande**
- GitHub: [@Rohhitfx](https://github.com/Rohhitfx)
- LinkedIn: [rohit-lande-46b979456](https://www.linkedin.com/in/rohit-lande-46b979456/)
- Email: [rohhitlandefx@gmail.com](mailto:rohhitlandefx@gmail.com)
