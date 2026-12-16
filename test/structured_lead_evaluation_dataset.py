STRUCTURED_LEAD_EVALUATION_DATASET = [
    {
        "message": "We urgently need an AI chatbot for our enterprise business. Our budget is approved.",
        "expected_business_need": "AI chatbot",
        "expected_urgency": "high",
        "expected_budget_mentioned": True,
        "expected_sentiment": "neutral",
    },
    {
        "message": "We are exploring options for a website redesign next quarter. No budget has been finalized yet.",
        "expected_business_need": "Website redesign",
        "expected_urgency": "low",
        "expected_budget_mentioned": False,
        "expected_sentiment": "neutral",
    },
    {
        "message": "We need customer support automation for our growing business. We have allocated a budget and would like to discuss the available solutions.",
        "expected_business_need": "Customer support automation",
        "expected_urgency": "medium",
        "expected_budget_mentioned": True,
        "expected_sentiment": "neutral",
    },
    {
        "message": "Our current website is experiencing serious issues and we need an immediate technical solution. Please help us as soon as possible.",
        "expected_business_need": "Website technical support",
        "expected_urgency": "high",
        "expected_budget_mentioned": False,
        "expected_sentiment": "negative",
    },
    {
        "message": "We are interested in implementing a CRM system to manage our sales team. We would like to understand the available options before making a decision.",
        "expected_business_need": "CRM system",
        "expected_urgency": "medium",
        "expected_budget_mentioned": False,
        "expected_sentiment": "neutral",
    }
]