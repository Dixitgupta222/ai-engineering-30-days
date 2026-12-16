from app.services.lead_service import analyze_lead
from lead_evaluation_dataset import LEAD_EVALUATION_DATASET

def test_lead_priority_evaluation():

    expected = []
    actual = []

    for case in LEAD_EVALUATION_DATASET:

        prediction = analyze_lead(
            message=case["message"],
            company_size=case["company_size"],
        )

        expected.append(case["expected_priority"])
        actual.append(prediction["priority"])

    metrics = calculate_binary_metrics(expected, actual)
    multiclass_metrics = calculate_multiclass_metrics(
        expected,
        actual,
    )

    print("\nMulticlass Evaluation Report:")

    for priority, scores in multiclass_metrics.items():

        print(f"\n{priority.upper()} Priority")

        print(f"Precision: {scores['precision']:.2%}")
        print(f"Recall:    {scores['recall']:.2%}")
        print(f"F1 Score:  {scores['f1_score']:.2%}")

    print("\nEvaluation Report:")
    print(f"Accuracy:  {metrics['accuracy']:.2%}")
    print(f"Precision: {metrics['precision']:.2%}")
    print(f"Recall:    {metrics['recall']:.2%}")
    print(f"F1 Score:  {metrics['f1_score']:.2%}")
    print("\nConfusion Matrix:")

    for key, value in metrics["confusion_matrix"].items():
        print(f"{key.replace('_', ' ').title():20}: {value}")
    assert len(expected) == len(LEAD_EVALUATION_DATASET)


def calculate_binary_metrics(expected, actual):

    total = len(expected)

    tp = sum(
        e == "high" and a == "high"
        for e, a in zip(expected, actual)
    )

    fp = sum(
        e != "high" and a == "high"
        for e, a in zip(expected, actual)
    )

    fn = sum(
        e == "high" and a != "high"
        for e, a in zip(expected, actual)
    )

    tn = sum(
        e != "high" and a != "high"
        for e, a in zip(expected, actual)
    )

    accuracy = (tp + tn) / total if total else 0

    precision = tp / (tp + fp) if (tp + fp) else 0

    recall = tp / (tp + fn) if (tp + fn) else 0

    f1_score = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) else 0
    )

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score,
        "confusion_matrix": {
            "true_positive": tp,
            "false_positive": fp,
            "false_negative": fn,
            "true_negative": tn,
        },
    }

def calculate_multiclass_metrics(expected, actual):

    classes = ["high", "medium", "low"]

    results = {}

    for label in classes:

        tp = sum(
            e == label and a == label
            for e, a in zip(expected, actual)
        )

        fp = sum(
            e != label and a == label
            for e, a in zip(expected, actual)
        )

        fn = sum(
            e == label and a != label
            for e, a in zip(expected, actual)
        )

        precision = tp / (tp + fp) if (tp + fp) else 0

        recall = tp / (tp + fn) if (tp + fn) else 0

        f1_score = (
            2 * precision * recall / (precision + recall)
            if (precision + recall) else 0
        )

        results[label] = {
            "precision": precision,
            "recall": recall,
            "f1_score": f1_score,
        }

    return results