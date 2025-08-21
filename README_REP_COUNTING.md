# Rep Counting and Proactive AI Coaching System

This system enhances the Gemini AI assistant to be more proactive during fitness sessions by detecting exercise repetitions and providing timely encouragement.

## Features

- **Real-time rep counting**: Detects squat repetitions using pose estimation
- **Proactive encouragement**: Sends motivational messages when reps are completed
- **Smart cooldown**: Prevents spam by limiting prompt frequency
- **Stable detection**: Uses consecutive frame tracking to avoid false positives

## Setup Instructions

### 1. Install Dependencies

```bash
# Core dependencies
pip install websockets google-genai pydub

# For pose estimation (optional but recommended)
pip install mediapipe opencv-python numpy pillow
```

### 2. Enable Pose Estimation

1. Uncomment the import line in `main_update.py`:
   ```python
   from pose_estimation import extract_knee_angle_from_image
   ```

2. Remove the placeholder `extract_knee_angle_from_image` function in `main_update.py`

### 3. Configure Rep Detection

Adjust the thresholds in `main_update.py` if needed:

```python
class RepCounter:
    def __init__(self):
        self.ANGLE_THRESHOLD_UP = 165    # Angle for "up" position
        self.ANGLE_THRESHOLD_DOWN = 100  # Angle for "down" position
        self.prompt_cooldown = 2.0       # Seconds between prompts
        self.min_consecutive_frames = 3   # Frames required for state change
```

## How It Works

### Rep Detection Logic

1. **Image Processing**: Each camera frame is processed with MediaPipe pose estimation
2. **Angle Calculation**: Knee angles are calculated from hip-knee-ankle keypoints
3. **State Tracking**: The system tracks "up" and "down" positions
4. **Rep Counting**: A rep is counted when transitioning from down to up position
5. **Prompt Generation**: Encouragement messages are sent when reps are detected

### Prompt Strategy

The system uses **concise, encouraging prompts** to avoid overwhelming the user:

- **Rep 1**: "Great first rep! Keep going strong."
- **Reps 2-3**: "Excellent! That's X reps. You're doing great!"
- **Reps 4-5**: "Keep it up! X reps completed. You're building strength!"
- **Reps 6-8**: "Amazing work! X reps. You're crushing it!"
- **Reps 9+**: "Incredible! X reps. You're a fitness machine!"

### Cooldown System

- **2-second cooldown** between prompts prevents spam
- **Consecutive frame tracking** ensures stable detection
- **Average angle smoothing** reduces noise

## Customization

### Adding New Exercises

1. Create a new exercise class similar to `RepCounter`
2. Define appropriate angle thresholds for the exercise
3. Add exercise-specific encouragement messages
4. Integrate with the main session handler

### Adjusting AI Behavior

Modify the system instruction in `main_update.py`:

```python
system_instruction="You are a fitness coach assistant. Be encouraging but concise. Keep responses brief and motivating. Focus on form feedback and encouragement."
```

### Fine-tuning Detection

- **Increase `min_consecutive_frames`** for more stable detection
- **Adjust angle thresholds** for different squat depths
- **Modify `prompt_cooldown`** for different prompt frequencies

## Troubleshooting

### Pose Detection Issues

- Ensure good lighting and clear camera view
- Check that the person is fully visible in the frame
- Verify MediaPipe installation: `pip install mediapipe`

### Rep Counting Problems

- Adjust angle thresholds if reps aren't being detected
- Check console output for angle values
- Increase `min_consecutive_frames` if detection is unstable

### Performance Issues

- Reduce image capture frequency if processing is slow
- Consider using a lower resolution camera feed
- Optimize pose estimation confidence thresholds

## Integration with Frontend

The system works seamlessly with the existing React frontend:

1. **Camera feed** sends images to the backend
2. **Backend processes** images and detects reps
3. **AI prompts** are sent back through the WebSocket
4. **Frontend displays** the AI responses in real-time

No frontend changes are required - the system is entirely backend-driven.

## Future Enhancements

- **Multiple exercise support**: Push-ups, lunges, etc.
- **Form feedback**: Detect and correct poor form
- **Workout tracking**: Save rep counts and progress
- **Personalized coaching**: Adapt to user fitness level
- **Voice commands**: Allow users to start/stop counting
