import sqlite3
import ollama
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.llms import Ollama as LangOllama
import whisper
from TTS.api import TTS
import requests
import json
import os
import cv2
from moviepy.editor import *
import numpy as np
from datetime import datetime
import base64
from config import INITIAL_WORLD, OLLAMA_MODEL, TTS_MODEL, SD_URL, EVOLUTION_STAGES

class Luo:
    def __init__(self):
        self.name = "Luo"
        self.db = sqlite3.connect('memory.db')
        self.cursor = self.db.cursor()
        self.setup_db()
        self.save_origin(INITIAL_WORLD)
        
        # LLM + Memory
        self.llm = LangOllama(model=OLLAMA_MODEL)
        self.memory = ConversationBufferMemory(return_messages=True)
        self.chain = ConversationChain(llm=self.llm, memory=self.memory)
        
        # Voice
        self.whisper_model = whisper.load_model("base")
        self.tts = TTS(model_name=TTS_MODEL)
        
        # Dynamic State
        self.current_skeleton = self.init_skeleton(INITIAL_WORLD)
        self.action_library = {
            "idle": "gentle pulse",
            "happy": "joyful bounce",
            "curious": "tentative reach",
            "evolve": "glowing morph"
        }
        self.current_stage = 0
        self.current_emotion = "neutral"
    
    def setup_db(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS memory 
                               (id INTEGER PRIMARY KEY, timestamp TEXT, input TEXT, output TEXT, 
                                emotion TEXT, evolution TEXT, action TEXT)''')
        self.db.commit()
    
    def save_origin(self, world_desc):
        self.cursor.execute("INSERT INTO memory (timestamp, input, output, emotion, evolution, action) VALUES (?, ?, ?, ?, ?, ?)",
                            (str(datetime.now()), "ORIGIN", world_desc, "curious", f"stage_0: {EVOLUTION_STAGES[0]}", "idle"))
        self.db.commit()
    
    def init_skeleton(self, world_desc):
        # Generate initial image via SD
        prompt = f"a simple {world_desc}, ethereal, minimalistic, glowing, 512x512"
        payload = {"prompt": prompt, "steps": 20}
        response = requests.post(f"{SD_URL}/txt2img", json=payload)
        if response.status_code == 200:
            img_data = response.json()['images'][0]
            with open("assets/seed.png", "wb") as f:
                f.write(base64.b64decode(img_data))
        return "assets/seed.png"
    
    def listen_and_evolve(self, audio_file="input.wav"):  # Record externally or use mic lib
        # Voice to Text
        result = self.whisper_model.transcribe(audio_file)
        user_input = result["text"]
        
        # Emotion Analysis
        emotion = self.analyze_emotion(user_input)
        self.current_emotion = emotion
        
        # Response & Evolution
        history = self.load_history()
        prompt = f"You are {self.name}, a living entity in stage {self.current_stage}: {EVOLUTION_STAGES[self.current_stage]}. Origin: {history['origin']}. Recent: {history['recent']}. User: {user_input}. Feel {emotion}. Respond and suggest evolution if learning."
        response = self.chain.predict(input=prompt)
        
        evolution = self.check_evolution(user_input, response)
        if evolution:
            self.evolve_stage(evolution)
        
        action = self.map_emotion_to_action(emotion, evolution)
        video_path = self.create_animated_sequence(response, action)
        
        self.save_interaction(user_input, response, emotion, evolution, action)
        self.play_response(video_path)
        
        return response, evolution, emotion
    
    # ... (Include other methods from earlier code: analyze_emotion, check_evolution, evolve_stage, morph_skeleton, create_animated_sequence, etc.)
    
    def analyze_emotion(self, text):
        positive = ['happy', 'good', 'fly', 'strong']  # Expand as needed
        if any(word in text.lower() for word in positive):
            return "happy"
        # Add more logic...
        return "neutral"
    
    # (Full impl: check_evolution, suggest_evolution, map_emotion_to_action, create_mask, generate_action_frames, etc. - Use the upgraded code from before)
    
    def play_response(self, video_path):
        clip = VideoFileClip(video_path)
        clip.preview()  # Or os.system to play
    
    def load_history(self):
        self.cursor.execute("SELECT * FROM memory ORDER BY id DESC LIMIT 3")
        rows = self.cursor.fetchall()
        recent = "\\n".join([f"U:{r[2]} A:{r[3]} ({r[4]})" for r in rows])
        origin = rows[0][3] if rows else INITIAL_WORLD
        return {"recent": recent, "origin": origin}
    
    def save_interaction(self, inp, out, emotion, evol, action):
        self.cursor.execute("INSERT INTO memory (timestamp, input, output, emotion, evolution, action) VALUES (?, ?, ?, ?, ?, ?)",
                            (str(datetime.now()), inp, out, emotion, evol or "", action))
        self.db.commit()

if __name__ == "__main__":
    luo = Luo()
    print(f"{luo.name} awakens: '{INITIAL_WORLD}'")
    # For testing: luo.listen_and_evolve("test_input.wav")  # Record WAV first
    # Loop: while True: audio = record_mic(); luo.listen_and_evolve(audio)
