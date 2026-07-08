import json
import uuid
from sqlalchemy import text
from config import engine
from encoder import CustomEncoder

def fetch_data(query: str):
    with engine.connect() as connection:
        result = connection.execute(text(query))
        #return[dict(row) for row in result.mappings().fetchall()]
        return [
            {"pipeline_id": str(uuid.uuid4()), **dict(row)} 
            for row in result.mappings().fetchall()
        ]

def save_json(data: list,filename: str):
    with open(filename,"w",encoding="utf-8") as f:
        json.dump(data,f,cls=CustomEncoder,indent=4)
