# Whisper AI Real-time Transcription Dashboard

A complete real-time voice transcription application using OpenAI Whisper and React.js.

## Features

- 🎤 **Real-time Voice Recording** - Capture audio from microphone
- 🔊 **Live Audio Visualization** - Real-time audio level monitoring  
- 📝 **Instant Transcription** - Convert speech to text using Whisper AI
- 🌍 **Multi-language Support** - Support for 10+ languages
- 📊 **Live Statistics** - Word count and character count
- 💾 **Export Functionality** - Download transcripts as text files
- ⚡ **WebSocket Streaming** - Low-latency real-time communication
- 📱 **Responsive Design** - Works on desktop and mobile devices

## Quick Start

### Prerequisites

- **Node.js** (v16 or higher)
- **Python** (v3.8 or higher)
- **npm** or **yarn**

### 1. Setup Frontend (React App)

```bash
# Install frontend dependencies
npm install

# Start the React development server
npm start
```

The frontend will be available at `http://localhost:3000`

### 2. Setup Backend (Python Server)

```bash
# Install Python dependencies
pip install -r requirements.txt

# Or run the automated setup
python setup_server.py

# Start the Whisper transcription server
python server.py
```

The backend server will be available at `http://localhost:9090`

### 3. Start Transcribing

1. Open your browser to `http://localhost:3000`
2. Make sure the server connection shows "🟢 Connected"
3. Click "Start Recording" and speak into your microphone
4. Watch your speech get transcribed in real-time!

## Project Structure

```
whisper-transcription-dashboard/
├── public/
│   └── index.html              # HTML template
├── src/
│   ├── App.js                  # Main React component
│   ├── App.css                 # Styles
│   ├── index.js                # React entry point
│   └── index.css               # Global styles
├── server.py                   # Whisper WebSocket server
├── setup_server.py            # Server setup script
├── requirements.txt            # Python dependencies
├── package.json               # Node.js dependencies
└── README.md                  # This file
```

## Configuration

### Frontend Settings

- **Language**: Choose from English, Spanish, French, German, Italian, Portuguese, Russian, Japanese, Korean, Chinese, or Auto-detect
- **Model Size**: Select from Tiny (fastest), Base (balanced), Small (better accuracy), or Medium (best accuracy)

### Backend Configuration

The server automatically:
- Detects GPU availability (CUDA) for faster processing
- Falls back to CPU if GPU is not available
- Downloads required Whisper models on first use

## Supported Languages

- English (en)
- Spanish (es) 
- French (fr)
- German (de)
- Italian (it)
- Portuguese (pt)
- Russian (ru)
- Japanese (ja)
- Korean (ko)
- Chinese (zh)
- Auto-detect (auto)

## API Endpoints

### WebSocket Events

**Client to Server:**
- `audio_chunk` - Send audio data for transcription
- `change_model` - Request model change

**Server to Client:**
- `transcript` - Transcription result with confidence score
- `status` - Connection and model status updates
- `error` - Error messages

## Troubleshooting

### Common Issues

1. **"Disconnected" Status**
   - Make sure the Python server is running: `python server.py`
   - Check that port 9090 is not blocked by firewall

2. **"Could not access microphone"**
   - Grant microphone permissions in your browser
   - Ensure no other applications are using the microphone

3. **Poor Transcription Quality**
   - Try a larger model (Small or Medium)
   - Ensure good audio quality and minimal background noise
   - Check microphone settings and positioning

4. **Slow Performance**
   - Use GPU acceleration if available
   - Try a smaller model (Tiny or Base) for faster processing
   - Close other resource-intensive applications

### Browser Compatibility

- ✅ Chrome 70+
- ✅ Firefox 65+
- ✅ Safari 12+
- ✅ Edge 79+

### System Requirements

**Frontend:**
- Modern web browser with WebRTC support
- Microphone access permissions

**Backend:**
- Python 3.8+
- 4GB+ RAM (8GB+ recommended for larger models)
- GPU with CUDA support (optional, for faster processing)

## Development

### Adding New Features

1. **Frontend**: Modify `src/App.js` and `src/App.css`
2. **Backend**: Update `server.py` with new WebSocket events
3. **Dependencies**: Update `package.json` or `requirements.txt`

### Custom Model Integration

To use custom Whisper models or fine-tuned versions:

1. Replace the model loading in `server.py`:
```python
self.model = whisper.load_model("path/to/your/model")
```

2. Update the model options in the frontend dropdown

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review server logs for error messages
3. Ensure all dependencies are correctly installed
4. Test with different browsers and model sizes

## Performance Tips

- Use **GPU acceleration** when available for 3-5x speed improvement
- Choose **smaller models** (tiny/base) for real-time applications
- **Chunk audio** appropriately (2-3 seconds) for best latency/accuracy balance
- **Close other applications** that might use the microphone
- Use a **good quality microphone** for better transcription accuracy