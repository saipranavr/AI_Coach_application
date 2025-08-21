# Technical Architecture Summary for Research Paper

## System Architecture

Our real-time AI fitness coaching system employs a **client-server architecture** with **WebSocket communication** for low-latency bidirectional data exchange. The system integrates computer vision, pose estimation, and conversational AI to provide proactive exercise guidance.

### Core Components

**Frontend (React + TypeScript)**: 
- Real-time camera feed capture and audio processing via Web Audio API
- WebSocket client for bidirectional communication
- Custom UI components with Radix UI and Tailwind CSS

**Backend (Python + WebSockets)**:
- Async WebSocket server handling concurrent connections
- Google Gemini 2.0 Flash Live API integration for multimodal AI conversation
- MediaPipe pose estimation for real-time exercise rep counting

### WebSocket Communication Protocol

The system uses **persistent WebSocket connections** on port 9084 with the following data flow:

```
Client ←→ WebSocket Server ←→ Gemini API
  ↑           ↑                ↑
Camera    Pose Estimation   AI Responses
Audio     Rep Counting     Voice Synthesis
```

**Message Flow**:
1. Client establishes WebSocket connection and streams real-time audio (PCM) and video (JPEG) data
2. Backend processes media through pose estimation and forwards to Gemini API
3. AI responses returned as text and synthesized audio via WebSocket
4. Rep detection triggers proactive coaching prompts

### Real-Time Data Processing

**Audio Pipeline**: Microphone → Web Audio API → AudioWorklet → PCM Encoding → WebSocket → Gemini API

**Video Pipeline**: Camera → Canvas Capture → JPEG Encoding → WebSocket → MediaPipe → Rep Detection

**AI Response Pipeline**: Gemini API → Text Response → Voice Synthesis → Audio Encoding → WebSocket → Client

### Pose Estimation & Rep Counting

**MediaPipe Integration**:
- 33 body keypoint detection including hip, knee, and ankle landmarks
- Real-time knee angle calculation for squat detection
- State machine tracking "up" (>165°) and "down" (<100°) positions
- Consecutive frame validation (3 frames minimum) to prevent false positives
- 2-second cooldown system between coaching prompts

**Rep Detection Algorithm**:
```python
def count_squat_reps(knee_angle):
    # Angle thresholds: UP > 165°, DOWN < 100°
    # Consecutive frame validation (3 frames minimum)
    # Cooldown system (2-second minimum between prompts)
    # Progressive encouragement based on rep count
```

### Proactive AI Coaching

**Prompt Strategy**:
- Concise, encouraging messages to avoid overwhelming users
- Progressive encouragement based on rep count (1, 2-3, 4-5, 6-8, 9+)
- Context-aware conversation maintenance across sessions
- System instruction: "Be encouraging but concise. Keep responses brief and motivating."

### Performance Optimizations

**Latency Reduction**:
- Persistent WebSocket connections throughout sessions
- Efficient binary data transmission
- Non-blocking async I/O operations
- Optimized audio chunk processing

**Resource Management**:
- Streaming data processing without full buffering
- Configurable pose estimation confidence thresholds
- Compressed image transmission (JPEG quality 0.8)

### Technical Specifications

**Frontend**: React 18, TypeScript, WebRTC, Web Audio API, 16kHz audio sampling, 1280x720 video resolution

**Backend**: Python 3.8+, websockets library, google-genai, mediapipe, opencv-python

**Network**: ~1-2 Mbps bandwidth, <100ms latency, WebSocket reconnection with exponential backoff

**Data Formats**: 16-bit PCM audio, JPEG video (0.8 quality), UTF-8 JSON messages

### Security & Scalability

**Data Privacy**: Local pose estimation processing, no persistent data storage, secure API key management

**Session Management**: Persistent conversation context, rep counter state maintenance, graceful error recovery

**Modular Design**: Independent frontend/backend modules, configurable parameters, extensible architecture for new exercises

This architecture enables **real-time, responsive AI coaching** with minimal latency while maintaining system reliability and scalability for fitness applications.
