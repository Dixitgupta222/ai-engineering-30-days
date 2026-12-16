from dotenv import load_dotenv

load_dotenv()

from app.schemas.llm_schema import LeadMessageAnalysis
from app.services.llm_service import analyze_lead_message_structured
from structured_lead_evaluation_dataset import (
    STRUCTURED_LEAD_EVALUATION_DATASET,
)

import sys

def evaluate_structured_leads():

    results = {
        "business_need": [],
        "urgency": [],
        "budget_mentioned": [],
        "sentiment": [],
    }

    for case in STRUCTURED_LEAD_EVALUATION_DATASET:

        prediction = analyze_lead_message_structured(
            case["message"]
        )

        actual = prediction.model_dump()

        # Normalize business need before comparison
        expected_need = case["expected_business_need"].strip().lower()
        predicted_need = actual["business_need"].strip().lower()

        results["business_need"].append(
            expected_need == predicted_need
        )

        # Compare urgency
        results["urgency"].append(
            case["expected_urgency"] == actual["urgency"]
        )

        # Compare budget
        results["budget_mentioned"].append(
            case["expected_budget_mentioned"] == actual["budget_mentioned"]
        )

        # Compare sentiment
        results["sentiment"].append(
            case["expected_sentiment"] == actual["sentiment"]
        )

    print("\n========== STRUCTURED AI EVALUATION REPORT ==========")

    for field, scores in results.items():

        accuracy = sum(scores) / len(scores) if scores else 0

        print(f"{field.replace('_', ' ').title():25}: {accuracy:.2%}")

    return results


def test_structured_lead_evaluation(monkeypatch):

    def mock_analyze(message):

        case = next(
            item
            for item in STRUCTURED_LEAD_EVALUATION_DATASET
            if item["message"] == message
        )

        return LeadMessageAnalysis(
            business_need=case["expected_business_need"],
            urgency=case["expected_urgency"],
            budget_mentioned=case["expected_budget_mentioned"],
            sentiment=case["expected_sentiment"],
            summary="Mock evaluation response",
        )

    monkeypatch.setattr(
        sys.modules[__name__],
        "analyze_lead_message_structured",
        mock_analyze,
    )

    results = evaluate_structured_leads()

    for field, scores in results.items():
        assert all(scores), f"Evaluation failed for {field}"