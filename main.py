from agent import ComplaintAgent
from classifier import CONFIDENCE_WARNING

SAMPLE_COMPLAINTS = [
    "The Wi-Fi in the library is very slow",
    "The AC in room B12 is not working",
    "Someone is harassing students near the cafeteria",
    "The teacher has not uploaded my midterm marks",
    "The morning bus is always late",
    "My laptop was stolen from the computer lab",
]

def show_evaluation(metrics):
    print("=" * 70)
    print("CLASSIFIER EVALUATION (held-out sample data)")
    print("=" * 70)
    print(f"Training examples : {metrics['train_size']}")
    print(f"Test examples     : {metrics['test_size']}")
    print(f"Accuracy          : {metrics['accuracy']:.2%}  ")
    print(f"Test  on all sample accuracy: {metrics['cv_accuracy']:.2%} ")
    print()
    print(metrics["report"])
    
def collect_complaint_texts():
    print("Enter student complaints, one per line.")
    print("Type 'demo' to load sample complaints. \n")
    texts = []
    while True:
        try:
            line = input(f"Complaint {len(texts) + 1}> ").strip()
        except EOFError:
            break
        if line == "":
            break
        if line.lower() == "demo":
            return list(SAMPLE_COMPLAINTS)
        texts.append(line)
    return texts


def show_results(complaints, result, fifo_cost):
    rank_of = {c.id: position for position, c in enumerate(result.order, 1)}

    print()
    print("=" * 70)
    print("COMPLAINT ANALYSIS")
    print("=" * 70)
    for c in complaints:
        note = ""
        if c.method == "model" and c.confidence < CONFIDENCE_WARNING:
            note = "  (low confidence - please review)"
        print(f"[{c.id}] {c.text}")
        print(f"     Department : {c.department} "
              f"({c.method}, confidence {c.confidence:.0%}){note}")
        print(f"     Urgency    : {c.urgency}/5   Priority weight: {c.priority}")
        print(f"     Est. time  : {c.service_time} min")
        print(f"     Position   : #{rank_of[c.id]}")
        if c.department == "Security" and c.urgency >= 5:
            print("     ! If anyone is in immediate danger, contact campus "
                  "security / emergency services directly.")
        print()

    print("=" * 70)
    print(f"RECOMMENDED HANDLING ORDER  (method: {result.method})")
    print("=" * 70)
    clock = 0
    for position, c in enumerate(result.order, 1):
        print(f"{position}. [{c.id}] {c.department:<10} urgency {c.urgency}  "
              f"starts at minute {clock:>3}  - {c.short_text()}")
        clock += c.service_time

    print()
    print(f"States expanded by search       : {result.nodes_expanded}")
    print(f"Weighted waiting, entered order : {fifo_cost}")
    print(f"Weighted waiting, recommended   : {result.cost}")
    if fifo_cost > 0:
        saved = (fifo_cost - result.cost) / fifo_cost
        print(f"Reduction                       : {saved:.0%}")
    print("\nThese are demonstration estimates, not official service standards.")


def main():
    agent = ComplaintAgent()
    show_evaluation(agent.metrics)

    texts = collect_complaint_texts()
    if not texts:
        print("No complaints entered.")
        return

    complaints = [agent.handle(t) for t in texts]
    result, fifo_cost = agent.recommend_order(complaints)
    show_results(complaints, result, fifo_cost)


if __name__ == "__main__":
    main()
