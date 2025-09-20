# Luo: Your Local Evolving AI Companion

Luo is a dynamic, voice-interactive AI entity that lives on your machine. Start with an initial "world" (e.g., a glowing seed), speak to it—it listens (Whisper), learns (Ollama + memory DB), responds (TTS), and **evolves** its animated form (Stable Diffusion + MoviePy). It remembers everything, grows stages (seed → creature → guardian), and animates actions based on emotions.

## Features
- **Persistent Life**: SQLite memory for history, evolutions, emotions.
- **Voice-Driven**: Mic input → evolution (e.g., "learn to fly" → wings + flap animation).
- **Visual Evolution**: Gradual morphs (inpainting) from abstract to complex forms.
- **Animations**: Simple 2D (pulse, jump, morph) with lip-sync.
- **Local-First**: No API keys; Ollama for brain, SD for visuals.

## Quick Start
1. **Prerequisites**:
   - Python 3.10+.
   - GPU recommended (NVIDIA for SD speed).
   - Install Ollama: `curl -fsSL https://ollama.com/install.sh | sh` → `ollama pull llama3`.
   - Install Stable Diffusion WebUI: Clone https://github.com/AUTOMATIC1111/stable-diffusion-webui & run `./webui.sh` (port 7860).

2. **Setup**:

   git clone <your-repo> Luo
   cd Luo
   pip install -r requirements.txt
   bash setup.sh  # Or manually: pip install extras

3. **Run**:

   python luo.py

- Edit `config.py` for initial world (e.g., "a glowing blue seed in void").
- Speak into mic: "Teach me to grow wings." → Watch it evolve & animate!

## Usage
- First run: Generates initial form (`assets/seed.png`) via SD prompt.
- Interact: Record short audio clips (or type for testing).
- Evolve: After 3-5 learns, it upgrades stages (log in console).
- Backup: Copy `memory.db` to save its "soul".

## Customization
- Initial Prompt: In `config.py`, change `INITIAL_WORLD`.
- Models: Swap Ollama model or TTS voice.
- Animations: Extend `action_library` in `luo.py`.

## Limitations
- First morph: 10-30s (GPU speeds to <5s).
- Animations: Basic 2D; extend with Spine2D for pro.

License: MIT. Fork & evolve Luo! 🌱✨
