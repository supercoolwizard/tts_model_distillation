import torch
import json
from transformers import pipeline, AutoConfig


class StudentModel:
    def __init__(self, model_name, input_path, output_path):
        self.model_name = model_name
        self.input_path = input_path
        self.output_path = output_path
    
    def forward(self):
        pipe = pipeline(
            "automatic-speech-recognition", 
            model=self.model_name, 
            device="cpu"
        )
        result = pipe(self.input_path)

        with open(self.output_path, "w") as f:
            json.dump(result, f, indent=4)

    
    


    