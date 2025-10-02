from dotenv import load_dotenv
import os
from dataclasses import dataclass

load_dotenv(override=True)

@dataclass
class Config:
    api_key: str = os.getenv('OPENAI_API_KEY')
    model_id: str = "gpt-4.1-mini" # "gemini-2.5-flash"
    temperature: float = 0.0
    batch_length: int = 20
    max_workers: int = 20
    max_char_buffer: int = 1000
    data_dir: str = "data"
    output_dir: str = "output"
    paper_dir: str = "papers"
    descriptions_file: str = "descriptions.json"
    visualization_dir: str = "output/visualization"
    extraction_passes: int = 1
