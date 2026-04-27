# 🎯 Advanced Facial Recognition Attendance System

A **real-time facial recognition-based attendance system** built using **Python, OpenCV, Haar Cascade Classifier, and LBPH algorithm**.  
This project automates attendance marking by detecting and recognizing faces from a live video feed.  
Developed collaboratively by **Me and my friends**.

---

## 🚀 Features
- 📸 **Face Detection**: Real-time face detection using Haar Cascade Classifier.
- 🧠 **Face Recognition**: Identifies registered faces using LBPH algorithm.
- 📝 **Automatic Attendance**: Stores attendance records in a structured CSV/Excel file.
- 🔍 **Dataset Creation**: Capture and store images of new faces for training.
- ⚡ **Lightweight & Fast**: Runs efficiently on most systems without GPUs.

---

## 🧰 Tech Stack
- **Language**: Python  
- **Libraries**: OpenCV, NumPy, Pandas  
- **Algorithms**: Haar Cascade (Detection), LBPH (Recognition)  
- **Database**: CSV/Excel  
- **IDE**: Any (VS Code, PyCharm, Jupyter, etc.)

---

## 🧠 Algorithms Used

### 🔍 Haar Cascade Classifier
Haar Cascade is an **object detection algorithm** used to quickly detect faces in images or video streams.  
It uses:
- **Grayscale conversion** to speed up detection.
- **Haar-like features** to identify facial structures such as eyes, nose, and mouth.
- A **cascade of classifiers** that filters out non-face regions efficiently.

✅ **Pros:** Fast, real-time, lightweight.  
⚠️ **Cons:** Can be sensitive to lighting and orientation changes.

---

### 🧠 LBPH (Local Binary Patterns Histograms)
LBPH is a **face recognition algorithm** that represents faces using simple texture descriptors.

Steps:
1. Convert the image to **grayscale**.  
2. For each pixel, compare neighbors and form a **binary pattern**.  
3. Divide the image into grids and calculate **histograms** of patterns.  
4. Combine histograms into a feature vector and compare for recognition.

✅ **Pros:** Simple, effective, robust to lighting variations.  
⚠️ **Cons:** Less accurate than deep learning, but perfect for small projects.

📌 In this project:
- **Haar Cascade** detects faces.
- **LBPH** recognizes and matches faces with the trained dataset.

---

## 📂 Project Structure
```
📦 Advanced-Facial-Recognition-Attendance-System
 ┣ 📂 dataset/             # Captured face images
 ┣ 📂 trainer/             # Trained LBPH model
 ┣ 📜 dataset_creator.py   # Script for creating dataset
 ┣ 📜 trainer.py           # Script for training LBPH model
 ┣ 📜 recognizer.py        # Script for recognition & attendance
 ┗ 📜 attendance.csv       # Attendance record
```

---

## 🌟 Future Enhancements
- Use **Deep Learning (CNN)** for higher accuracy.
- Integrate with **SQL Database** instead of CSV.
- Deploy as a **Web or Desktop App**.
- Add **GUI for easy management**.

---

⭐ If you found this helpful, don’t forget to **star this repo** on GitHub!
