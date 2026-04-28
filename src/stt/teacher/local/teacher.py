import httpx
import asyncio
import os
import torch
import json
from transformers import pipeline, AutoConfig


class TeacherModel:
    def __init__(self, model_name):
        self.model_name = model_name
        self.pipe = pipeline(
            "automatic-speech-recognition", 
            model=self.model_name, 
            device="cpu"
        )
    
    def forward(self, input_path):
        result = self.pipe(input_path)
        return result

    
    


    
