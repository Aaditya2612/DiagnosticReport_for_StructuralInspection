import cv2
import numpy as np


def analyze_thermal_image(image_path):

    img = cv2.imread(image_path)

    if img is None:
        return "Image could not be analyzed."

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    hot_mask = cv2.inRange(hsv, (0,120,120), (35,255,255))

    cold_mask = cv2.inRange(hsv, (90,80,80), (130,255,255))

    hot_pixels = np.sum(hot_mask > 0)
    cold_pixels = np.sum(cold_mask > 0)

    total_pixels = img.shape[0] * img.shape[1]

    hot_ratio = hot_pixels / total_pixels
    cold_ratio = cold_pixels / total_pixels

    observation = ""

    if hot_ratio > 0.05:
        observation += "Hot thermal anomaly detected. "

    if cold_ratio > 0.05:
        observation += "Cold thermal anomaly detected (possible moisture). "

    if observation == "":
        observation = "No major thermal anomaly detected."

    return observation
