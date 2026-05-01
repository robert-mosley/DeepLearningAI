import json
from evaluator import evaluate
from llm_analyzer import analyze_failures

with open("data.json", "r") as f:
    data = json.load(f)

results = evaluate(data)

print(f"Accuracy: {results['accuracy']:.2f}")

analysis = analyze_failures(results["failures"])

print("\n--- Failure Analysis ---")
print(analysis)