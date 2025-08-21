"""
Pose estimation module using MediaPipe for rep counting.
Install with: pip install mediapipe opencv-python numpy
"""

import cv2
import mediapipe as mp
import numpy as np
import base64
from io import BytesIO
from PIL import Image

class PoseEstimator:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
    def calculate_angle(self, a, b, c):
        """
        Calculate angle between three points.
        
        Args:
            a, b, c: Points as (x, y) coordinates
                    b is the vertex of the angle
        
        Returns:
            angle: Angle in degrees
        """
        a = np.array([a.x, a.y])
        b = np.array([b.x, b.y])
        c = np.array([c.x, c.y])
        
        radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
        angle = np.abs(radians * 180.0 / np.pi)
        
        if angle > 180.0:
            angle = 360 - angle
            
        return angle
    
    def extract_knee_angle_from_image(self, image_data):
        """
        Extract knee angle from base64 encoded image data.
        
        Args:
            image_data: Base64 encoded image data
            
        Returns:
            knee_angle: Knee angle in degrees, or None if detection failed
        """
        try:
            # Decode base64 image
            image_bytes = base64.b64decode(image_data)
            image = Image.open(BytesIO(image_bytes))
            image_np = np.array(image)
            
            # Convert to RGB if needed
            if len(image_np.shape) == 3 and image_np.shape[2] == 3:
                image_rgb = cv2.cvtColor(image_np, cv2.COLOR_BGR2RGB)
            else:
                image_rgb = image_np
            
            # Process with MediaPipe
            results = self.pose.process(image_rgb)
            
            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                
                # Get keypoints for knee angle calculation
                # Left leg: hip, knee, ankle
                left_hip = landmarks[self.mp_pose.PoseLandmark.LEFT_HIP]
                left_knee = landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE]
                left_ankle = landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE]
                
                # Right leg: hip, knee, ankle
                right_hip = landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP]
                right_knee = landmarks[self.mp_pose.PoseLandmark.RIGHT_KNEE]
                right_ankle = landmarks[self.mp_pose.PoseLandmark.RIGHT_ANKLE]
                
                # Calculate angles for both legs
                left_knee_angle = self.calculate_angle(left_hip, left_knee, left_ankle)
                right_knee_angle = self.calculate_angle(right_hip, right_knee, right_ankle)
                
                # Use the average of both legs, or the one that's more visible
                # (lower angle means more bent, which is more likely to be the active leg)
                if left_knee_angle < right_knee_angle:
                    knee_angle = left_knee_angle
                else:
                    knee_angle = right_knee_angle
                
                print(f"Detected knee angle: {knee_angle:.1f}°")
                return knee_angle
            else:
                print("No pose landmarks detected")
                return None
                
        except Exception as e:
            print(f"Error in pose estimation: {e}")
            return None

# Global pose estimator instance
pose_estimator = PoseEstimator()

def extract_knee_angle_from_image(image_data):
    """
    Wrapper function to extract knee angle from image data.
    This is the function that should be imported and used in main_update.py
    """
    return pose_estimator.extract_knee_angle_from_image(image_data)

# Example usage and testing
if __name__ == "__main__":
    # Test with a sample image
    print("Pose estimation module loaded successfully!")
    print("To use this in main_update.py, add:")
    print("from pose_estimation import extract_knee_angle_from_image")
