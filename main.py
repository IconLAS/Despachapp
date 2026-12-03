from fastapi import FastAPI
from pathlib import Path
app = FastAPI()

DIR_NAME = Path(__file__).parent
FILE_PATH = DIR_NAME / "main.py"
