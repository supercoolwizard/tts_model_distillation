import torch
from transformers import AutoProcessor, MoonshineForConditionalGeneration
from datasets import load_dataset

processor = AutoProcessor.from_pretrained("UsefulSensors/moonshine-tiny")
model = MoonshineForConditionalGeneration.from_pretrained("UsefulSensors/moonshine-tiny")

ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")

inputs = processor(ds[0]["audio"]["array"], return_tensors="pt")
input_values = inputs.input_values

generated_ids = model.generate(input_values, max_new_tokens=100)

transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
transcription


# class StudentModel:
#     def __init__(self, model_name, is_fine_tune):
#         self.model_name = model_name,
#         self.is_fine_tune = is_fine_tune

    