from classifier import predict_department, train_model
from complaint import Complaint
from search import astar_schedule, weighted_wait
from triage import estimate_service_time, estimate_urgency, priority_score


class ComplaintAgent:
    def __init__(self):
        self.model, self.metrics = train_model()
        self._next_id = 1

    def handle(self, text):
        department, method, confidence = predict_department(self.model, text)
        urgency = estimate_urgency(text)
        priority = priority_score(urgency)
        service_time = estimate_service_time(department)

        complaint = Complaint(
            id=self._next_id,
            text=text,
            department=department,
            method=method,
            confidence=confidence,
            urgency=urgency,
            priority=priority,
            service_time=service_time,
        )
        self._next_id += 1
        return complaint

    def recommend_order(self, complaints):
       
        result = astar_schedule(complaints)
        fifo_cost = weighted_wait(complaints)
        return result, fifo_cost
