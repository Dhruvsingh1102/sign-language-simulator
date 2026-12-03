# Sign Language Simulator — Real-Time ASL Learning & Gesture Recognition

## 1. Problem Statement
Learning American Sign Language (ASL) through static charts or pre-recorded videos does not tell learners whether their hand posture is actually correct. **Sign Language Simulator** bridges this gap by combining an interactive learning platform with **real-time computer vision and machine learning feedback** using a standard webcam.

---

## 2. Project Objective
- Provide an accessible, interactive web platform for learning and practicing ASL alphabets and fingerspelled words.
- Use **real-time hand landmark tracking** and **supervised ML classification** to verify the user's hand sign live and show a confidence score (`0%–100%`).
- Track individual learner progress across sessions using user accounts and a local SQLite database.

---

## 3. How the AI & Computer Vision Pipeline Works
1. **Live Frame Capture (`OpenCV`):** Captures real-time video from the user's webcam, mirrors the feed for natural interaction, and converts frames to RGB.
2. **Hand Skeletal Landmark Detection (`MediaPipe Hands`):** Detects **21 3D hand joint landmarks** on the user's hand and overlays skeletal connections in real time.
3. **Position-Invariant Feature Normalization (`model.py`):** Subtracts the minimum `(x, y)` coordinates of the detected hand (`x - min_x`, `y - min_y`) to build a **42-feature vector**. This makes recognition independent of where the hand appears in the camera frame.
4. **Multi-Model Classification (`Scikit-learn`):** Routes each of the **24 supported static ASL letters** (`A–Y`, excluding motion-based `Q` and `Z`) to one of **3 specialized pre-trained classifiers** (`model1.p`, `model2.p`, `model3.p`) with calibrated confidence thresholds (`0.70–0.75`) to compute a live accuracy progress bar.

---

## 4. Key Modules & Features
- **User Authentication & Profile (`app.py`, `pages/1_Your_Profile.py`):** Login/signup system backed by **SQLite** (`simulator.db` with `Profile`, `Alphabet`, and `Words` tables) to track learned letters and words.
- **Learn Alphabets (`pages/2_Learn_Alphabets.py`):** Side-by-side reference sign video and live webcam detection to practice each letter with instant feedback.
- **Learn Words (`pages/3_Learn_Words.py`):** Practice fingerspelling complete words letter-by-letter with real-time visual highlighting.
- **Quiz Time (`pages/4_Quiz_Time.py`):** Video-based multiple-choice quiz to test sign recognition skills.
- **Practice Zone (`pages/5_Practice_Zone.py`):** Randomized live gesture challenges with real-time confidence scoring and score tracking.

---

## 5. Tech Stack
| Layer | Technologies Used |
| :--- | :--- |
| **Frontend / Web UI** | Streamlit, Custom CSS, Lottie Animations |
| **Computer Vision** | OpenCV (`cv2`), Google MediaPipe Hands |
| **Machine Learning** | Scikit-learn, NumPy, Pickle (`model1.p`, `model2.p`, `model3.p`) |
| **Database & Auth** | SQLite3 (`signlingo.db`), `streamlit-login-auth-ui` |

---

## 6. Project Structure
```text
sign-language-simulator/
├── app.py                       # Main entry point, auth UI & SQLite setup
├── model.py                     # MediaPipe landmark extraction & ML inference
├── components.py                # Reusable progress bar, video & word highlight UI
├── styles.py                    # Custom CSS & layout styling
├── urls.py / video_urls.txt     # ASL reference video mappings
├── simulator.db                 # SQLite database for user progress
├── requirements.txt             # Python dependencies
├── assets/login_hero.png        # Custom UI illustration
├── .streamlit/config.toml       # Streamlit theme/app configuration
├── asl_detection_models/        # Pre-trained ML classifiers (model1-3.p)
└── pages/                       # Multi-page Streamlit modules (Profile, Learn, Quiz, Practice)
```

---

## 7. How to Run Locally
**Prerequisite:** Python `3.10.0` and a working webcam.

```bash
git clone https://github.com/Dhruvsingh1102/sign-language-simulator.git
cd sign-language-simulator
pip install -r requirements.txt
streamlit run app.py
```

---

## 8. Future Scope
- Adding temporal sequence models (e.g., LSTM / Transformer on landmark sequences) to support dynamic/motion signs like `Q`, `Z`, and full conversational phrases.
- Text-to-speech output for translating detected signs into spoken audio.
