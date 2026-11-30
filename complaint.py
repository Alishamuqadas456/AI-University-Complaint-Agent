
from dataclasses import dataclass


@dataclass
class Complaint:
    id: int                 
    text: str               
    department: str         
    method: str             
    confidence: float       
    urgency: int            
    priority: int           
    service_time: int       

    def short_text(self, width=45):
        if len(self.text) <= width:
            return self.text
        return self.text[: width - 3] + "..."
