# Technical Architecture: Real-Time AI Fitness Coaching System

## System Overview

This application implements a real-time AI-powered fitness coaching system that combines computer vision, pose estimation, and conversational AI to provide proactive exercise guidance. The system uses WebSocket communication for low-latency bidirectional data exchange between a React frontend and Python backend.

## Architecture Components

### 1. Frontend (React + TypeScript)
- **Framework**: React 18 with TypeScript and Vite
- **UI Components**: Custom components built with Radix UI and Tailwind CSS
- **Real-time Communication**: WebSocket client for bidirectional data streaming
- **Media Handling**: Camera feed capture and audio processing via Web Audio API

### 2. Backend (Python + WebSockets)
- **Server**: Async WebSocket server using `websockets` library
- **AI Integration**: Google Gemini 2.0 Flash Live API for real-time multimodal conversation
- **Computer Vision**: MediaPipe pose estimation for exercise rep counting
- **Audio Processing**: Real-time audio streaming and processing

### 3. Communication Protocol
- **WebSocket Connection**: Persistent bidirectional connection on port 9084
- **Message Format**: JSON-based protocol for structured data exchange
- **Media Streaming**: Base64-encoded audio and image data transmission

## Technical Implementation Details

### WebSocket Architecture

```
Client (React) ←→ WebSocket Server (Python) ←→ Gemini API
     ↑                    ↑                        ↑
Camera Feed         Pose Estimation         AI Responses
Audio Stream        Rep Counting           Voice Synthesis
```

#### Message Flow:
1. **Setup Phase**: Client establishes WebSocket connection and sends configuration
2. **Media Streaming**: Real-time audio (PCM) and video (JPEG) data transmission
3. **AI Processing**: Backend processes media and sends to Gemini API
4. **Response Streaming**: AI responses returned as text and synthesized audio
5. **Rep Detection**: Pose estimation triggers proactive coaching prompts

### Real-Time Data Processing

#### Audio Pipeline:
```
Microphone → Web Audio API → AudioWorklet → PCM Encoding → WebSocket → Gemini API
```

#### Video Pipeline:
```
Camera → Canvas Capture → JPEG Encoding → WebSocket → MediaPipe → Rep Detection
```

#### AI Response Pipeline:
```
Gemini API → Text Response → Voice Synthesis → Audio Encoding → WebSocket → Client
```

### Pose Estimation Implementation

#### MediaPipe Integration:
- **Landmark Detection**: 33 body keypoints including hip, knee, and ankle
- **Angle Calculation**: Real-time knee angle computation for squat detection
- **State Machine**: Tracks "up" and "down" positions with consecutive frame validation
- **Rep Counting**: Detects complete squat repetitions with configurable thresholds

#### Rep Detection Algorithm:
```python
def count_squat_reps(knee_angle):
    # Angle thresholds: UP > 165°, DOWN < 100°
    # Consecutive frame validation (3 frames minimum)
    # Cooldown system (2-second minimum between prompts)
    # Progressive encouragement based on rep count
```

### Proactive AI Coaching System

#### Prompt Strategy:
- **Concise Messages**: Short, encouraging prompts to avoid overwhelming users
- **Progressive Encouragement**: Different messages based on rep count (1, 2-3, 4-5, 6-8, 9+)
- **Cooldown Mechanism**: 2-second minimum interval between prompts
- **Context Awareness**: AI maintains conversation context across sessions

#### System Instructions:
```
"You are a fitness coach assistant. Be encouraging but concise. 
Keep responses brief and motivating. Focus on form feedback and encouragement."
```

## Performance Optimizations

### Latency Reduction:
- **WebSocket Persistence**: Maintains connection throughout session
- **Binary Data**: Efficient audio/video transmission
- **Async Processing**: Non-blocking I/O operations
- **Audio Buffering**: Optimized audio chunk processing

### Resource Management:
- **Memory Efficiency**: Streaming data processing without full buffering
- **CPU Optimization**: Efficient pose estimation with configurable confidence thresholds
- **Network Optimization**: Compressed image transmission (JPEG quality 0.8)

## Security Considerations

### Data Privacy:
- **Local Processing**: Pose estimation runs on backend server
- **No Data Storage**: Real-time processing without persistent storage
- **Secure API Keys**: Environment variable management for API credentials

### Connection Security:
- **WebSocket Validation**: Input sanitization and error handling
- **Session Management**: Secure session handle persistence
- **Error Recovery**: Graceful connection failure handling

## Scalability Features

### Modular Design:
- **Component Separation**: Independent frontend/backend modules
- **Configurable Parameters**: Adjustable thresholds and settings
- **Extensible Architecture**: Easy addition of new exercises and features

### Session Management:
- **Session Resumption**: Persistent conversation context across reconnections
- **State Persistence**: Rep counter state maintained during session
- **Graceful Degradation**: System continues with reduced functionality on errors

## Technical Specifications

### Frontend Requirements:
- **Browser Support**: Modern browsers with WebRTC and Web Audio API
- **Performance**: 60fps video processing, 16kHz audio sampling
- **Memory**: Efficient canvas-based image processing

### Backend Requirements:
- **Python 3.8+**: Async/await support for concurrent operations
- **Dependencies**: websockets, google-genai, mediapipe, opencv-python
- **System Resources**: CPU for pose estimation, memory for session state

### Network Requirements:
- **Bandwidth**: ~1-2 Mbps for video streaming
- **Latency**: <100ms for real-time interaction
- **Reliability**: WebSocket reconnection with exponential backoff

## Integration Points

### External APIs:
- **Google Gemini 2.0 Flash Live**: Real-time multimodal AI conversation
- **MediaPipe**: Pose estimation and landmark detection
- **Web Audio API**: Browser-based audio processing

### Data Formats:
- **Audio**: 16-bit PCM, 16kHz sample rate
- **Video**: JPEG, 1280x720 resolution, 0.8 quality
- **Text**: UTF-8 encoded JSON messages

This architecture enables real-time, responsive AI coaching with minimal latency while maintaining system reliability and scalability.
