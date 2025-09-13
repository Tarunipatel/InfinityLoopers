#!/usr/bin/env python3
"""
FIXED Whisper AI Server - Solves audio conversion issues
"""

import os
import sys
import logging
from datetime import datetime
import numpy as np
import torch
import whisper
from flask import Flask, request
from flask_socketio import SocketIO, emit
import base64
import wave
import io

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'whisper-transcription-secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

class WhisperTranscriber:
    def __init__(self):
        self.model = None
        self.model_name = "base"
        self.load_model()

    def load_model(self, model_name="base"):
        try:
            logger.info(f"Loading Whisper model: {model_name}")
            device = "cuda" if torch.cuda.is_available() else "cpu"
            self.model = whisper.load_model(model_name, device=device)
            self.model_name = model_name
            logger.info(f"✅ Model {model_name} loaded successfully on {device}")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            if model_name != "tiny":
                self.load_model("tiny")
            else:
                raise e

    def transcribe_audio(self, audio_data, language="en"):
        try:
            # FIXED: Better audio data handling
            if isinstance(audio_data, str):
                # Base64 encoded audio
                audio_bytes = base64.b64decode(audio_data)
                audio_np = np.frombuffer(audio_bytes, dtype=np.int16).astype(np.float32) / 32768.0
            elif isinstance(audio_data, list):
                # Array of audio samples
                audio_np = np.array(audio_data, dtype=np.float32)
                # FIXED: Proper normalization
                if len(audio_np) > 0:
                    max_val = np.abs(audio_np).max()
                    if max_val > 1.0:
                        audio_np = audio_np / 32768.0
            else:
                audio_np = np.array(audio_data, dtype=np.float32)

            logger.info(f"🎵 Audio stats: shape={audio_np.shape}, min={audio_np.min():.3f}, max={audio_np.max():.3f}")

            # FIXED: Minimum audio length check
            min_samples = 8000  # 0.5 seconds at 16kHz
            if len(audio_np) < min_samples:
                logger.warning(f"Audio too short: {len(audio_np)} samples (need {min_samples})")
                return {"text": "", "confidence": 0.0}

            # FIXED: Ensure audio is not silent
            audio_power = np.mean(audio_np ** 2)
            if audio_power < 1e-6:
                logger.warning(f"Audio appears silent: power={audio_power}")
                return {"text": "", "confidence": 0.0}

            # FIXED: Normalize and pad audio properly
            audio_np = audio_np / (np.abs(audio_np).max() + 1e-8)

            # Transcribe
            language_param = None if language == "auto" else language
            result = self.model.transcribe(
                audio_np,
                language=language_param,
                task="transcribe",
                fp16=False,  # FIXED: Disable fp16 for stability
                verbose=True,  # FIXED: Enable verbose for debugging
                temperature=0.0,
                beam_size=5,  # FIXED: Better beam search
                best_of=5,
                condition_on_previous_text=False
            )

            text = result.get("text", "").strip()
            logger.info(f"🎯 Transcription: '{text}' (length: {len(text)})")

            return {
                "text": text,
                "confidence": 0.95 if len(text) > 0 else 0.0,
                "language": result.get("language", language),
                "segments": len(result.get("segments", []))
            }

        except Exception as e:
            logger.error(f"❌ Transcription error: {e}")
            return {"text": "", "confidence": 0.0, "error": str(e)}

transcriber = WhisperTranscriber()

@app.route('/')
def index():
    return f"""
    <h1>🎤 Whisper Transcription Server - FIXED VERSION</h1>
    <p><strong>Status:</strong> {'✅ Ready' if transcriber.model else '❌ Not Ready'}</p>
    <p><strong>Model:</strong> {transcriber.model_name}</p>
    <p><strong>Device:</strong> {'CUDA' if torch.cuda.is_available() else 'CPU'}</p>
    """

@socketio.on('connect')
def handle_connect():
    logger.info(f"👋 Client connected: {request.sid}")
    emit('status', {
        'message': 'Connected to FIXED Whisper server',
        'model': transcriber.model_name,
        'timestamp': datetime.now().isoformat()
    })

@socketio.on('audio_chunk')
def handle_audio_chunk(data):
    try:
        logger.info("🎵 Processing audio chunk...")

        audio_data = data.get('audio', [])
        language = data.get('language', 'en')

        if not audio_data:
            logger.warning("Empty audio data")
            return

        # Log first few samples for debugging
        if isinstance(audio_data, list) and len(audio_data) > 10:
            logger.info(f"📊 Audio samples: {audio_data[:10]}")

        result = transcriber.transcribe_audio(audio_data, language)

        emit('transcript', {
            'text': result['text'],
            'is_final': True,
            'confidence': result['confidence'],
            'language': result.get('language', language),
            'timestamp': datetime.now().isoformat(),
            'segments': result.get('segments', 0),
            'debug': f"Processed {len(audio_data)} samples"
        })

        if result['text']:
            logger.info(f"✅ SUCCESS: '{result['text']}'")
        else:
            logger.warning("⚠️  No transcription result")

    except Exception as e:
        logger.error(f"❌ Error: {e}")
        emit('error', {'message': str(e)})

if __name__ == '__main__':
    logger.info("🚀 Starting FIXED Whisper Server on port 9090")
    socketio.run(app, host='0.0.0.0', port=9090, debug=True)
