import json
from decimal import Decimal
from datetime import datetime,date

class CustomEncoder(json.JSONEncoder):
    def default(self,obj):
        if isinstance(obj,((datetime,date))):
            return obj.isoformat()
        if isinstance(obj,Decimal):
            return float(obj)
        return super().default(obj)