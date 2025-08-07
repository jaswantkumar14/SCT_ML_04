import numpy as np
import csv
import os

GESTURES = ['Fist', 'Palm', 'Peace']
SAMPLES_PER_GESTURE = 200  # Number of samples per gesture
LANDMARKS = 21 * 3  # 21 landmarks, each with x, y, z

os.makedirs('data', exist_ok=True)

def generate_landmarks(gesture_idx):
    # Generate synthetic landmark data with different means for each gesture
    if gesture_idx == 0:  # Fist
        return np.random.normal(loc=0.3, scale=0.05, size=LANDMARKS)
    elif gesture_idx == 1:  # Palm
        return np.random.normal(loc=0.6, scale=0.05, size=LANDMARKS)
    elif gesture_idx == 2:  # Peace
        arr = np.random.normal(loc=0.45, scale=0.05, size=LANDMARKS)
        # Simulate two fingers up by boosting some landmarks
        arr[6:12] += 0.2  # Just as an example
        return arr
    else:
        return np.random.normal(loc=0.5, scale=0.1, size=LANDMARKS)

with open('data/gesture_data.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    for gesture_idx, gesture in enumerate(GESTURES):
        for _ in range(SAMPLES_PER_GESTURE):
            landmarks = generate_landmarks(gesture_idx)
            row = list(landmarks) + [gesture_idx]
            writer.writerow(row)

print("Synthetic gesture dataset generated at data/gesture_data.csv")