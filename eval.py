def evaluate(data):
    correct = 0
    failures = []

    for item in data:
        if item["prediction"] == item["label"]:
            correct += 1
        else:
            failures.append(item)

    accuracy = correct / len(data)

    return {
        "accuracy": accuracy,
        "failures": failures
    }