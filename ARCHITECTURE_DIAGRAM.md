# AIOS-Skin - Complete System Architecture Diagram

```
╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                    AIOS-SKIN ECOSYSTEM                                         ║
║                         AI Operating System Skin - Complete Architecture                       ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝

┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                  🖥️  USER INTERFACE LAYER                                      │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌──────────────────────────┐  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │   LLM Terminal (Main)    │  │   AI Overlay Complete    │  │   Enhanced OCR Tray      │   │
│  │  llm_terminal.py         │  │  ai_overlay_complete.py  │  │  enhanced_ocr_tray.py    │   │
│  ├──────────────────────────┤  ├──────────────────────────┤  ├──────────────────────────┤   │
│  │ • Natural Language Input │  │ • System Tray Icon       │  │ • Advanced OCR Engine    │   │
│  │ • Project Path Selector  │  │ • Screen Selection UI    │  │ • Multi-Strategy OCR     │   │
│  │ • Command List View      │  │ • OCR Integration        │  │ • Keras + Tesseract      │   │
│  │ • Execution Log Panel    │  │ • Circle-to-Search       │  │ • Consistency Checking   │   │
│  │ • Status Bar             │  │ • Translation Service    │  │ • Result Editor          │   │
│  │                          │  │ • Context Menu           │  │ • AI Summarization       │   │
│  │ ┌──────────────────────┐ │  │                          │  │ • History Tracking       │   │
│  │ │ System Operations    │ │  │ ┌──────────────────────┐ │  │                          │   │
│  │ │ Window               │ │  │ │ Screen Selector      │ │  │ ┌──────────────────────┐ │   │
│  │ ├──────────────────────┤ │  │ ├──────────────────────┤ │  │ │ Image Processor      │ │   │
│  │ │ • Power Management   │ │  │ │ • Fullscreen Overlay │ │  │ ├──────────────────────┤ │   │
│  │ │ • File Operations    │ │  │ │ • Rectangle Drawing  │ │  │ │ • Quality Analysis   │ │   │
│  │ │ • Network Tools      │ │  │ │ • Screenshot Capture │ │  │ │ • Adaptive Preproc   │ │   │
│  │ │ • System Info        │ │  │ │ • High-DPI Support   │ │  │ │ • Multi-Strategy     │ │   │
│  │ │ • Applications       │ │  │ └──────────────────────┘ │  │ │ • Noise Reduction    │ │   │
│  │ └──────────────────────┘ │  │                          │  │ └──────────────────────┘ │   │
│  │                          │  └──────────────────────────┘  └──────────────────────────┘   │
│  │ ┌──────────────────────┐ │                                                                │
│  │ │ Debug Window (AI)    │ │  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ ├──────────────────────┤ │  │   Float Tools Complete   │  │   Fixed Tray System      │   │
│  │ │ • Error Analysis Tab │ │  │  float_tools_complete.py │  │  fixed_tray.py           │   │
│  │ │ • AI Solutions Tab   │ │  ├──────────────────────────┤  ├──────────────────────────┤   │
│  │ │ • Chain-of-Thought   │ │  │ • Always-on-Top Window   │  │ • Minimal Tray UI        │   │
│  │ │ • Pattern Matching   │ │  │ • Draggable Interface    │  │ • Quick Actions          │   │
│  │ │ • Fix Application    │ │  │ • Quick Access Buttons   │  │ • Simple Menu            │   │
│  │ └──────────────────────┘ │  │ • Transparent Overlay    │  │ • Lightweight            │   │
│  └──────────────────────────┘  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                                                │
│  Technology: PyQt5 | QtWidgets | QtCore | QtGui | PIL/Pillow | NumPy                         │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            │ HTTP/JSON API Calls
                                            │ (POST requests)
                                            ↓
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 🔌  SERVICE/API LAYER                                          │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │                          Assistant Service (Flask Microservice)                        │   │
│  │                                assistant_service.py                                     │   │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │  ┌─────────────────────────────────┐           ┌─────────────────────────────────┐    │   │
│  │  │  Endpoint: POST /nl2bash        │           │  Endpoint: POST /ask            │    │   │
│  │  ├─────────────────────────────────┤           ├─────────────────────────────────┤    │   │
│  │  │ Purpose: Natural Language       │           │ Purpose: Context-Aware Q&A      │    │   │
│  │  │          to Bash Commands       │           │          with AI                │    │   │
│  │  │                                 │           │                                 │    │   │
│  │  │ Input:                          │           │ Input:                          │    │   │
│  │  │  {                              │           │  {                              │    │   │
│  │  │    "task": "string"             │           │    "question": "string",        │    │   │
│  │  │  }                              │           │    "context": "string"          │    │   │
│  │  │                                 │           │  }                              │    │   │
│  │  │ Output:                         │           │                                 │    │   │
│  │  │  {                              │           │ Output:                         │    │   │
│  │  │    "commands": ["cmd1",...],    │           │  {                              │    │   │
│  │  │    "explain": "string",         │           │    "answer": "string"           │    │   │
│  │  │    "raw": "string"              │           │  }                              │    │   │
│  │  │  }                              │           │                                 │    │   │
│  │  │                                 │           │                                 │    │   │
│  │  │ Flow:                           │           │ Flow:                           │    │   │
│  │  │ 1. Receive task description    │           │ 1. Receive question + context   │    │   │
│  │  │ 2. Build system prompt         │           │ 2. Build assistant prompt       │    │   │
│  │  │ 3. Call Ollama API              │           │ 3. Call Ollama API              │    │   │
│  │  │ 4. Parse JSON response          │           │ 4. Extract answer               │    │   │
│  │  │ 5. Return command list          │           │ 5. Return answer text           │    │   │
│  │  └─────────────────────────────────┘           └─────────────────────────────────┘    │   │
│  │                                                                                         │   │
│  │  Configuration:                                                                         │   │
│  │  • Host: 127.0.0.1:8755 (localhost only)                                               │   │
│  │  • Mode: generate | chat (configurable)                                                │   │
│  │  • Timeout: 600 seconds                                                                │   │
│  │  • Logging: PYTHONUNBUFFERED=1                                                         │   │
│  │                                                                                         │   │
│  │  System Prompts:                                                                        │   │
│  │  SYSTEM_NL2BASH: "You are a command-generation assistant..."                          │   │
│  │  • Safety rules: prefer read-only, avoid destructive ops                               │   │
│  │  • Output format: JSON with commands array                                             │   │
│  │  • Temperature: 0.1 (deterministic)                                                    │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                │
│  Technology: Flask 2.0+ | Requests | JSON | YAML Configuration                               │
│  Port: 8755 | Protocol: HTTP | Format: JSON                                                  │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            │ HTTP API Calls
                                            │ (Ollama REST API)
                                            ↓
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               🤖  AI/LLM PROCESSING LAYER                                      │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │                              Ollama (Local LLM Runtime)                                │   │
│  │                           http://localhost:11434                                       │   │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │  ┌───────────────────────────┐            ┌───────────────────────────┐               │   │
│  │  │   API: /api/generate      │            │   API: /api/chat          │               │   │
│  │  ├───────────────────────────┤            ├───────────────────────────┤               │   │
│  │  │ • Single-turn generation  │            │ • Multi-turn conversation │               │   │
│  │  │ • Prompt-based inference  │            │ • Message history         │               │   │
│  │  │ • Streaming support       │            │ • Role-based dialogue     │               │   │
│  │  │ • Temperature control     │            │ • Context preservation    │               │   │
│  │  │                           │            │                           │               │   │
│  │  │ Request:                  │            │ Request:                  │               │   │
│  │  │ {                         │            │ {                         │               │   │
│  │  │   "model": "qwen2:0.5b",  │            │   "model": "qwen2:0.5b",  │               │   │
│  │  │   "prompt": "text",       │            │   "messages": [           │               │   │
│  │  │   "stream": false,        │            │     {"role": "system",    │               │   │
│  │  │   "options": {            │            │      "content": "..."},   │               │   │
│  │  │     "temperature": 0.1    │            │     {"role": "user",      │               │   │
│  │  │   }                       │            │      "content": "..."}    │               │   │
│  │  │ }                         │            │   ],                      │               │   │
│  │  │                           │            │   "stream": false         │               │   │
│  │  │ Response:                 │            │ }                         │               │   │
│  │  │ {                         │            │                           │               │   │
│  │  │   "response": "text",     │            │ Response:                 │               │   │
│  │  │   "done": true,           │            │ {                         │               │   │
│  │  │   "context": [...]        │            │   "message": {            │               │   │
│  │  │ }                         │            │     "content": "text"     │               │   │
│  │  └───────────────────────────┘            │   }                       │               │   │
│  │                                            │ }                         │               │   │
│  │  ┌────────────────────────────────────────┴───────────────────────────┘               │   │
│  │  │                    Model: qwen2:0.5b (Primary)                                     │   │
│  │  ├────────────────────────────────────────────────────────────────────────────────────┤   │
│  │  │ • Size: 0.5 billion parameters (352MB)                                             │   │
│  │  │ • Speed: Very fast (2-8 seconds per request)                                       │   │
│  │  │ • Memory: Low (~1GB RAM)                                                           │   │
│  │  │ • Quality: Good for command generation and simple Q&A                              │   │
│  │  │ • Context: 32k tokens                                                              │   │
│  │  │                                                                                     │   │
│  │  │ Alternative Models (optional):                                                     │   │
│  │  │ • qwen2:1.5b - Better quality, slower                                              │   │
│  │  │ • llama2:7b - Higher quality, much slower                                          │   │
│  │  │ • mistral:7b - Excellent reasoning, slower                                         │   │
│  │  │ • codellama:7b - Specialized for code                                              │   │
│  │  └────────────────────────────────────────────────────────────────────────────────────┘   │
│  │                                                                                         │   │
│  │  Features:                                                                              │   │
│  │  • GPU Acceleration (if CUDA available)                                                │   │
│  │  • CPU-only mode (fallback)                                                            │   │
│  │  • Model quantization (4-bit, 8-bit)                                                   │   │
│  │  • Concurrent requests (queue-based)                                                   │   │
│  │  • Context caching                                                                     │   │
│  │  • Stop sequences                                                                      │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                │
│  Technology: Ollama 0.1.x | Go-based Runtime | GGUF Model Format                             │
│  Hardware: CPU (x86_64) | Optional: NVIDIA GPU (CUDA) | AMD GPU (ROCm)                       │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            │ Parallel Processing
                                            ↓
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                            📸  OCR & IMAGE PROCESSING LAYER                                    │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌──────────────────────────────────┐         ┌──────────────────────────────────┐           │
│  │   Keras-OCR (Deep Learning)     │         │   Tesseract (Traditional)        │           │
│  │   Primary Engine                 │         │   Fallback Engine                │           │
│  ├──────────────────────────────────┤         ├──────────────────────────────────┤           │
│  │                                  │         │                                  │           │
│  │ Architecture:                    │         │ Engine: Tesseract 4.x/5.x        │           │
│  │ • CRNN (CNN + RNN)               │         │ Technology: Traditional CV       │           │
│  │ • Attention Mechanism            │         │                                  │           │
│  │ • Character Recognition          │         │ Modes:                           │           │
│  │ • Text Detection                 │         │ • PSM 6 (Uniform block)          │           │
│  │                                  │         │ • PSM 7 (Single line)            │           │
│  │ Model:                           │         │ • PSM 11 (Sparse text)           │           │
│  │ • Trained Weights:               │         │ • PSM 4 (Single column)          │           │
│  │   keras_ocr_trained_weights.h5   │         │ • PSM 3 (Auto page seg)          │           │
│  │ • Fallback: Pre-trained          │         │ • PSM 8 (Single word)            │           │
│  │                                  │         │                                  │           │
│  │ Input: RGB Image (PIL)           │         │ Input: Grayscale Image           │           │
│  │ Output: Text + Bounding Boxes    │         │ Output: Text + Confidence        │           │
│  │                                  │         │                                  │           │
│  │ Preprocessing:                   │         │ Preprocessing:                   │           │
│  │ • Minimal (preserve features)    │         │ • Aggressive enhancement         │           │
│  │ • RGB conversion                 │         │ • Grayscale conversion           │           │
│  │ • Adaptive scaling               │         │ • Multi-scale (2x, 3x, 4x)       │           │
│  │ • Optional enhancement           │         │ • Contrast boost (1.5x-3.0x)     │           │
│  └──────────────────────────────────┘         │ • Binary thresholding            │           │
│                                                │ • Noise removal                  │           │
│  ┌────────────────────────────────────────────┴──────────────────────────────────┘           │
│  │                    Smart Image Processor (Adaptive)                                       │
│  ├───────────────────────────────────────────────────────────────────────────────────────────┤
│  │                                                                                            │
│  │  Quality Analysis Pipeline:                                                               │
│  │  ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐                  │
│  │  │ Brightness  │→→→│  Contrast   │→→→│  Sharpness  │→→→│    Noise    │                  │
│  │  │  Detection  │   │  Measurement│   │  Calculation│   │    Level    │                  │
│  │  └─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘                  │
│  │         │                  │                  │                  │                        │
│  │         └──────────────────┴──────────────────┴──────────────────┘                        │
│  │                                       │                                                    │
│  │                                       ↓                                                    │
│  │                          ┌────────────────────────┐                                       │
│  │                          │  Adaptive Strategy     │                                       │
│  │                          │  Selection             │                                       │
│  │                          └────────────────────────┘                                       │
│  │                                       │                                                    │
│  │         ┌─────────────────────────────┼─────────────────────────────┐                    │
│  │         ↓                             ↓                             ↓                    │
│  │  ┌─────────────┐            ┌─────────────┐            ┌─────────────┐                  │
│  │  │Conservative │            │  Adaptive   │            │ Aggressive  │                  │
│  │  │   Strategy  │            │  Strategy   │            │  Strategy   │                  │
│  │  ├─────────────┤            ├─────────────┤            ├─────────────┤                  │
│  │  │• 2x scale   │            │• Dynamic    │            │• 4x scale   │                  │
│  │  │• Light enh  │            │• Based on   │            │• Heavy enh  │                  │
│  │  │• Preserve   │            │  stats      │            │• Aggressive │                  │
│  │  └─────────────┘            │• Optimized  │            │• Binary     │                  │
│  │                              └─────────────┘            └─────────────┘                  │
│  │                                                                                            │
│  │  Consistency Checking:                                                                    │
│  │  1. Run both Keras-OCR and Tesseract                                                      │
│  │  2. Calculate text similarity (SequenceMatcher)                                           │
│  │  3. Score results by:                                                                     │
│  │     • Text length                                                                         │
│  │     • Character variety                                                                   │
│  │     • Word count                                                                          │
│  │     • Engine preference (Keras > Tesseract)                                               │
│  │  4. Return best result with confidence indicator                                          │
│  └───────────────────────────────────────────────────────────────────────────────────────────┘
│                                                                                                │
│  Technology: Keras-OCR 0.9+ | Tesseract 4.1+ | OpenCV | PIL/Pillow | NumPy | SciPy          │
│  Languages: 100+ (via Tesseract language packs)                                              │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            │ Parallel Processing
                                            ↓
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              🌐  TRANSLATION LAYER                                             │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │                         Argos Translate (Offline Neural MT)                            │   │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │  Technology: OpenNMT-based Neural Machine Translation                                  │   │
│  │  Type: Sequence-to-Sequence with Attention                                             │   │
│  │  Execution: 100% Local (No Internet Required)                                          │   │
│  │                                                                                         │   │
│  │  Supported Language Pairs: 100+ (Bidirectional)                                        │   │
│  │  ┌─────────────────────────────────────────────────────────────────────────────────┐   │   │
│  │  │ Major Languages:                                                                 │   │   │
│  │  │ • English ↔ Spanish, French, German, Italian, Portuguese                        │   │   │
│  │  │ • English ↔ Chinese (Simplified/Traditional), Japanese, Korean                  │   │   │
│  │  │ • English ↔ Arabic, Russian, Hindi, Bengali, Turkish                            │   │   │
│  │  │ • English ↔ Polish, Dutch, Swedish, Danish, Norwegian                           │   │   │
│  │  │ • And many more combinations...                                                 │   │   │
│  │  └─────────────────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                                         │   │
│  │  Architecture:                                                                          │   │
│  │  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐          │   │
│  │  │   Package    │→→→│  Download    │→→→│   Install    │→→→│  Translate   │          │   │
│  │  │   Index      │   │   Model      │   │   to Local   │   │     Text     │          │   │
│  │  └──────────────┘   └──────────────┘   └──────────────┘   └──────────────┘          │   │
│  │                                                                                         │   │
│  │  Usage Flow:                                                                            │   │
│  │  1. Get clipboard text                                                                 │   │
│  │  2. Check if language pair installed                                                   │   │
│  │  3. If not installed:                                                                  │   │
│  │     a. Update package index                                                            │   │
│  │     b. Download model (~50-200MB per pair)                                             │   │
│  │     c. Install to ~/.local/share/argos-translate                                       │   │
│  │  4. Perform translation                                                                │   │
│  │  5. Copy result to clipboard                                                           │   │
│  │                                                                                         │   │
│  │  Performance:                                                                           │   │
│  │  • Speed: 1-3 seconds for typical text                                                 │   │
│  │  • Quality: Good for general text, technical terms preserved                           │   │
│  │  • Memory: ~200-500MB per model                                                        │   │
│  │  • Offline: Complete local execution                                                   │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                │
│  Technology: Argos Translate 1.8+ | OpenNMT | CTranslate2 | SentencePiece                    │
│  Storage: ~/.local/share/argos-translate/packages/                                           │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            │ All operations route through
                                            ↓
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                           💾  CONFIGURATION & DATA LAYER                                       │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │                              Configuration Management                                   │   │
│  │                               config/config.yaml                                        │   │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │  ollama:                                    # AI Model Configuration                    │   │
│  │    model: "qwen2:0.5b"                      # Model identifier                         │   │
│  │    host: "http://localhost:11434"           # Ollama server                            │   │
│  │    mode: "generate"                         # generate | chat                          │   │
│  │                                                                                         │   │
│  │  terminal:                                  # Terminal Settings                         │   │
│  │    temperature: 0.1                         # LLM temperature (deterministic)          │   │
│  │                                                                                         │   │
│  │  overlay:                                   # Overlay Configuration                     │   │
│  │    hotkeys:                                                                             │   │
│  │      ocr: "ctrl+alt+o"                      # OCR trigger                              │   │
│  │      ask: "ctrl+alt+s"                      # Circle-to-search trigger                 │   │
│  │      translate: "ctrl+alt+t"                # Translation trigger                      │   │
│  │    always_on_top: true                      # Window behavior                          │   │
│  │    opacity: 0.2                             # Overlay transparency                     │   │
│  │                                                                                         │   │
│  │  translate:                                 # Translation Settings                      │   │
│  │    from: "en"                               # Source language (ISO 639-1)              │   │
│  │    to: "hi"                                 # Target language                          │   │
│  │                                                                                         │   │
│  │  security:                                  # Safety Settings                           │   │
│  │    require_confirm: true                    # Confirm before executing commands        │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │                                  Data Storage                                           │   │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │  • ~/.config/advanced-ocr/config.yaml        (OCR-specific settings)                   │   │
│  │  • ~/.local/share/argos-translate/            (Translation models)                     │   │
│  │  • ~/.ollama/                                 (Ollama models and cache)                │   │
│  │  • ./logs/                                    (Application logs)                       │   │
│  │    ├── terminal.log                           (Terminal execution log)                 │   │
│  │    ├── execution.log                          (Command execution log)                  │   │
│  │    ├── debug.log                              (Debug information)                      │   │
│  │    └── assistant.log                          (Service logs)                           │   │
│  │  • /tmp/                                      (Debug images, temporary data)           │   │
│  │  • keras_ocr_trained_weights.h5               (Trained OCR model)                      │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                │
│  Technology: YAML | JSON | File System | Logging                                             │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            │ System-level integration
                                            ↓
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│                          🔧  SYSTEM INTEGRATION LAYER                                          │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  ┌───────────────────────────┐  ┌───────────────────────────┐  ┌───────────────────────────┐ │
│  │   Systemd Services        │  │   Desktop Launchers       │  │   Shell Scripts           │ │
│  │   systemd/                │  │   desktop/                │  │   bin/                    │ │
│  ├───────────────────────────┤  ├───────────────────────────┤  ├───────────────────────────┤ │
│  │                           │  │                           │  │                           │ │
│  │ aios-assistant.service    │  │ aios-overlay.desktop      │  │ run_terminal.sh           │ │
│  │ ┌───────────────────────┐ │  │ ┌───────────────────────┐ │  │ run_assistant.sh          │ │
│  │ │ [Unit]                │ │  │ │ Name: AI Overlay     │ │  │ run_ai_overlay.sh         │ │
│  │ │ Description: Service  │ │  │ │ Exec: run_overlay.sh │ │  │ run_overlay_clean.sh      │ │
│  │ │                       │ │  │ │ Type: Application    │ │  │ run_overlay_fixed.sh      │ │
│  │ │ [Service]             │ │  │ │ Categories: Utility  │ │  │ run_overlay_sudo.sh       │ │
│  │ │ ExecStart: ...        │ │  │ │ Terminal: false      │ │  │ start_complete_overlay.sh │ │
│  │ │ Restart: on-failure   │ │  │ └───────────────────────┘ │  │ start_fixed_tray.sh       │ │
│  │ │ Environment: ...      │ │  │                           │  │                           │ │
│  │ │                       │ │  │ aios-terminal.desktop     │  │ Features:                 │ │
│  │ │ [Install]             │ │  │ ┌───────────────────────┐ │  │ • Python venv activation  │ │
│  │ │ WantedBy: default     │ │  │ │ Name: LLM Terminal   │ │  │ • Error handling          │ │
│  │ └───────────────────────┘ │  │ │ Exec: run_terminal.sh│ │  │ • Log redirection         │ │
│  │                           │  │ │ Type: Application    │ │  │ • Background execution    │ │
│  │ Commands:                 │  │ │ Categories: Dev      │ │  │ • PID management          │ │
│  │ • systemctl --user enable │  │ │ Terminal: false      │ │  └───────────────────────────┘ │
│  │ • systemctl --user start  │  │ └───────────────────────┘ │                               │ │
│  │ • systemctl --user status │  │                           │                               │ │
│  │ • journalctl --user -u    │  │ Location:                 │                               │ │
│  └───────────────────────────┘  │ ~/.local/share/          │                               │ │
│                                  │   applications/           │                               │ │
│                                  └───────────────────────────┘                               │ │
│                                                                                                │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │                            Command Execution Engine                                     │   │
│  ├────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │  Execution Flow:                                                                        │   │
│  │  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐           │   │
│  │  │ Generate │→→→│  Review  │→→→│  Select  │→→→│ Execute  │→→→│   Log    │           │   │
│  │  │ Commands │   │ Commands │   │  Items   │   │  Bash    │   │  Output  │           │   │
│  │  └──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘           │   │
│  │                                                      │                                  │   │
│  │                                                      ↓                                  │   │
│  │                                              ┌──────────────┐                          │   │
│  │                                              │ Exit Code    │                          │   │
│  │                                              │ != 0 ?       │                          │   │
│  │                                              └──────────────┘                          │   │
│  │                                                      │                                  │   │
│  │                                         ┌────────────┴────────────┐                    │   │
│  │                                         ↓                         ↓                    │   │
│  │                                  ┌──────────┐             ┌──────────┐                │   │
│  │                                  │ Success  │             │  Error   │                │   │
│  │                                  │ Continue │             │  Debug   │                │   │
│  │                                  └──────────┘             └──────────┘                │   │
│  │                                                                  │                      │   │
│  │                                                                  ↓                      │   │
│  │                                                           DebugWindow                   │   │
│  │                                                           (AI Analysis)                 │   │
│  │                                                                                         │   │
│  │  Special Command Handling:                                                             │   │
│  │  • cd commands: Change Python working directory                                        │   │
│  │  • sudo commands: Request user confirmation                                            │   │
│  │  • Background jobs: Track with &                                                       │   │
│  │  • Pipes and redirects: Full bash support                                              │   │
│  │  • Environment variables: Preserved across commands                                    │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                │
│  Technology: Bash | subprocess | systemd | XDG Desktop Entries                               │
│  Integration: System tray | Application menu | Keyboard shortcuts                            │
└────────────────────────────────────────────────────────────────────────────────────────────────┘


╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                  DATA FLOW EXAMPLES                                            ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝

┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│  Example 1: Natural Language Command Generation Flow                                          │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  User Input: "Create Flutter YouTube clone app"                                               │
│       ↓                                                                                        │
│  [LLM Terminal GUI]                                                                            │
│       ↓                                                                                        │
│  generate_commands("create")                                                                   │
│       ↓                                                                                        │
│  call_llm_for_commands(task, type, path)                                                       │
│       ↓                                                                                        │
│  HTTP POST → http://127.0.0.1:8755/nl2bash                                                     │
│  {                                                                                             │
│    "task": "User Request: Create Flutter YouTube clone                                        │
│             Task Type: create                                                                  │
│             Current Project Path: ~/Projects                                                   │
│             Output JSON with: reasoning, commands[], project_type"                             │
│  }                                                                                             │
│       ↓                                                                                        │
│  [Assistant Service - Flask]                                                                   │
│       ↓                                                                                        │
│  /nl2bash endpoint                                                                             │
│       ↓                                                                                        │
│  Build system prompt + user task                                                               │
│       ↓                                                                                        │
│  HTTP POST → http://localhost:11434/api/generate                                              │
│  {                                                                                             │
│    "model": "qwen2:0.5b",                                                                      │
│    "prompt": "System: You are a command-generation assistant...                               │
│               User: Task: Create Flutter YouTube clone...",                                    │
│    "stream": false,                                                                            │
│    "options": {"temperature": 0.1}                                                             │
│  }                                                                                             │
│       ↓                                                                                        │
│  [Ollama LLM - Local]                                                                          │
│       ↓                                                                                        │
│  Process prompt with qwen2:0.5b model                                                          │
│       ↓                                                                                        │
│  Generate JSON response                                                                        │
│       ↓                                                                                        │
│  Response: {                                                                                   │
│    "response": "{                                                                              │
│      'reasoning': 'To create a Flutter YouTube clone...',                                      │
│      'commands': [                                                                             │
│        {'command': 'mkdir -p ~/Projects', 'description': 'Create directory'},                 │
│        {'command': 'cd ~/Projects', 'description': 'Navigate'},                               │
│        {'command': 'flutter create youtube_clone', 'description': 'Create project'},          │
│        {'command': 'cd youtube_clone', 'description': 'Enter project'},                       │
│        {'command': 'flutter pub add http provider', 'description': 'Add dependencies'}        │
│      ],                                                                                        │
│      'project_type': 'flutter'                                                                 │
│    }"                                                                                          │
│  }                                                                                             │
│       ↓                                                                                        │
│  [Assistant Service] Extract JSON from response                                               │
│       ↓                                                                                        │
│  Return to GUI: {                                                                              │
│    "commands": [...],                                                                          │
│    "explain": "...",                                                                           │
│    "project_type": "flutter"                                                                   │
│  }                                                                                             │
│       ↓                                                                                        │
│  [LLM Terminal GUI] Display commands in list                                                   │
│       ↓                                                                                        │
│  User clicks "Execute Selected"                                                                │
│       ↓                                                                                        │
│  For each checked command:                                                                     │
│    subprocess.Popen(["bash", "-c", command])                                                   │
│    Capture stdout/stderr                                                                       │
│    Log to execution panel                                                                      │
│    Check exit code                                                                             │
│       ↓                                                                                        │
│  Success → Continue to next command                                                            │
│  Failure → Open DebugWindow with AI analysis                                                   │
└────────────────────────────────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│  Example 2: OCR Circle-to-Search Flow                                                         │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  User Action: Right-click tray → "Circle to Search"                                           │
│       ↓                                                                                        │
│  [AI Overlay Complete]                                                                         │
│       ↓                                                                                        │
│  Show ScreenSelector (fullscreen overlay)                                                      │
│       ↓                                                                                        │
│  User draws selection rectangle                                                                │
│       ↓                                                                                        │
│  Capture selected area → PIL Image                                                             │
│       ↓                                                                                        │
│  Enhanced preprocessing:                                                                       │
│  • Grayscale conversion                                                                        │
│  • 4x upscaling (LANCZOS)                                                                      │
│  • Contrast enhancement (4.0x)                                                                 │
│  • Auto-detect background                                                                      │
│  • Adaptive thresholding                                                                       │
│  • Median filter (noise removal)                                                               │
│  • Sharpening                                                                                  │
│       ↓                                                                                        │
│  Multi-config OCR (try 4 configurations):                                                      │
│       ↓                                                                                        │
│  pytesseract.image_to_string(image, config="--oem 3 --psm 6")                                 │
│  pytesseract.image_to_string(image, config="--oem 3 --psm 7")                                 │
│  pytesseract.image_to_string(image, config="--oem 3 --psm 11")                                │
│  pytesseract.image_to_string(image, config="--oem 3 --psm 4")                                 │
│       ↓                                                                                        │
│  Choose best result (longest text)                                                             │
│       ↓                                                                                        │
│  Extracted text: "The quick brown fox jumps over the lazy dog"                                │
│       ↓                                                                                        │
│  Show input dialog: "What would you like to ask about this text?"                             │
│       ↓                                                                                        │
│  User enters: "Translate this to Spanish"                                                      │
│       ↓                                                                                        │
│  HTTP POST → http://127.0.0.1:8755/ask                                                         │
│  {                                                                                             │
│    "question": "Translate this to Spanish",                                                    │
│    "context": "The quick brown fox jumps over the lazy dog"                                   │
│  }                                                                                             │
│       ↓                                                                                        │
│  [Assistant Service] /ask endpoint                                                             │
│       ↓                                                                                        │
│  Build prompt: "Answer briefly and helpfully.                                                  │
│                 Context: The quick brown fox...                                                │
│                 Question: Translate this to Spanish"                                           │
│       ↓                                                                                        │
│  HTTP POST → Ollama → Generate response                                                        │
│       ↓                                                                                        │
│  AI Response: "El zorro marrón rápido salta sobre el perro perezoso"                          │
│       ↓                                                                                        │
│  Return to GUI                                                                                 │
│       ↓                                                                                        │
│  Show result dialog with:                                                                      │
│  • Original text                                                                               │
│  • Question                                                                                    │
│  • AI answer                                                                                   │
└────────────────────────────────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│  Example 3: Error Debug Flow                                                                   │
├────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                │
│  Command fails: "flutter create my_app" → Exit code 127                                       │
│       ↓                                                                                        │
│  Capture: command="flutter create my_app"                                                      │
│          error="bash: flutter: command not found"                                              │
│          exit_code=127                                                                         │
│          context={project_type: 'flutter', task_type: 'create'}                               │
│       ↓                                                                                        │
│  Auto-open DebugWindow                                                                         │
│       ↓                                                                                        │
│  [Pattern-Based Solutions] (Immediate)                                                         │
│  Analyze error pattern:                                                                        │
│  • "flutter" in command → Flutter project                                                      │
│  • "command not found" → Installation issue                                                    │
│  • Exit code 127 → Missing executable                                                          │
│       ↓                                                                                        │
│  Generate immediate solutions:                                                                 │
│  1. Install Flutter via snap                                                                   │
│  2. Manual Flutter installation                                                                │
│  3. Check PATH configuration                                                                   │
│       ↓                                                                                        │
│  Display in Solutions tab                                                                      │
│       ↓                                                                                        │
│  [AI Analysis] (Background thread)                                                             │
│       ↓                                                                                        │
│  Build enhanced prompt:                                                                        │
│  "You are an expert Linux system administrator.                                                │
│   Analyze this command failure:                                                                │
│                                                                                                │
│   FAILED COMMAND: flutter create my_app                                                        │
│   ERROR DETAILS: bash: flutter: command not found                                              │
│   SYSTEM CONTEXT:                                                                              │
│   - OS: Linux (Debian)                                                                         │
│   - Directory: /home/user/Projects                                                             │
│   - Project: flutter                                                                           │
│                                                                                                │
│   Provide EXACTLY 3 solutions:                                                                 │
│   SOLUTION_1: Quick Fix                                                                        │
│   COMMANDS: [command list]                                                                     │
│   SOLUTION_2: Comprehensive Fix                                                                │
│   COMMANDS: [command list]                                                                     │
│   SOLUTION_3: Alternative                                                                      │
│   COMMANDS: [command list]"                                                                    │
│       ↓                                                                                        │
│  HTTP POST → /nl2bash                                                                          │
│       ↓                                                                                        │
│  Ollama generates detailed analysis                                                            │
│       ↓                                                                                        │
│  Parse response:                                                                               │
│  • Extract 3 solutions                                                                         │
│  • Parse command lists                                                                         │
│  • Extract reasoning                                                                           │
│       ↓                                                                                        │
│  Update DebugWindow:                                                                           │
│  • Chain-of-Thought tab: Show AI reasoning                                                     │
│  • Solutions tab: Display AI-generated fixes                                                   │
│       ↓                                                                                        │
│  User selects "SOLUTION_1: Install via Snap"                                                   │
│       ↓                                                                                        │
│  Click "Apply Selected Solution"                                                               │
│       ↓                                                                                        │
│  Commands added to main terminal                                                               │
│       ↓                                                                                        │
│  User clicks "Execute"                                                                         │
│       ↓                                                                                        │
│  Run: sudo apt update                                                                          │
│       sudo snap install flutter --classic                                                      │
│       flutter doctor                                                                           │
│       ↓                                                                                        │
│  Success! → Continue workflow                                                                  │
└────────────────────────────────────────────────────────────────────────────────────────────────┘


╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                  KEY TECHNOLOGIES                                              ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝

Frontend:          PyQt5, PIL/Pillow, NumPy, OpenCV
Backend/Service:   Flask, Requests, PyYAML
AI/ML:             Ollama (qwen2:0.5b), Keras-OCR, TensorFlow, Keras
OCR:               Tesseract 4.x/5.x, pytesseract
Translation:       Argos Translate, OpenNMT, CTranslate2
System:            systemd, subprocess, XDG Desktop, Bash
Storage:           YAML config, File system, Model files
Integration:       System tray, Desktop launchers, Keyboard shortcuts

╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                              DEPLOYMENT ARCHITECTURE                                           ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝

Development Mode:
  • Manual launch of components
  • Virtual environment activation
  • Debug logging enabled
  • Hot-reload for testing

User Desktop Mode:
  • systemd user service (assistant)
  • Desktop launchers (.desktop files)
  • Keyboard shortcuts
  • System tray integration
  • Auto-start on login

Server/Multi-User Mode:
  • systemd system service
  • Centralized assistant service
  • Multiple client connections
  • Shared model cache
  • Resource management

Containerized Mode (Future):
  • Docker/Podman containers
  • Volume mounts for config
  • Network mode: host
  • GPU passthrough (optional)

╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                  SECURITY MODEL                                                ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝

Data Privacy:
  ✓ All processing happens locally
  ✓ No cloud API calls (unless optional)
  ✓ Screen captures are ephemeral
  ✓ No telemetry or usage tracking
  ✓ Clipboard access only when needed

Command Execution Safety:
  ✓ User review before execution
  ✓ Checkbox selection (granular control)
  ✓ sudo commands require confirmation
  ✓ Read-only operations preferred
  ✓ Execution logging for audit

Network Security:
  ✓ Assistant service: localhost only (127.0.0.1)
  ✓ Ollama: localhost only
  ✓ No external API calls for core features
  ✓ Optional: HTTPS for remote access

File System:
  ✓ User-level permissions only
  ✓ No system file modification
  ✓ Logs in user directory
  ✓ Config in ~/.config

╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                              PERFORMANCE CHARACTERISTICS                                       ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝

Resource Usage (Typical):
  CPU:    10-30% during inference | <5% idle
  Memory: 500MB-1GB total (all services)
  Disk:   ~2GB (models + cache)
  Network: None (offline operation)

Response Times (Intel i5, 8GB RAM):
  Command Generation:  3-8 seconds
  OCR Extraction:      2-5 seconds
  Translation:         1-3 seconds
  Screen Selection:    <100ms (instant)
  Command Execution:   Variable

Scalability:
  Concurrent Users:    Single-user desktop app
  Image Size:          Up to 4K (3840×2160)
  Text Length:         Up to 10,000 characters
  Model Loading:       One-time (cached)

Model Sizes:
  qwen2:0.5b:          352MB
  qwen2:1.5b:          934MB
  Keras-OCR weights:   ~100MB
  Argos models:        50-200MB per language pair

═══════════════════════════════════════════════════════════════════════════════════════════════════

                              Created: October 22, 2025
                              Version: 2.0.0
                              Architecture: Modular, Layered, Event-Driven
                              License: MIT
```
