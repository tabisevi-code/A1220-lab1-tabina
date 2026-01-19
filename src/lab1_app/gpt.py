# gpt.py
import json
from openai import OpenAI

CATEGORIES = [
    "Meals",
    "Transport",
    "Lodging",
    "Office Supplies",
    "Entertainment",
    "Other",
]

client = OpenAI()


def sanitize_amount(amount):
    """
    Sanitize and convert a parsed amount string to a float.

    Args:
        amount (str): Amount value parsed from the receipt.

    Returns:
        float or None: Numeric amount as a float if conversion succeeds,
        otherwise None.
    """
    if amount is None:
        return None

    if isinstance(amount, str):
        cleaned = amount.replace("$", "").strip()
        try:
            return float(cleaned)
        except ValueError:
            return None

    return None


def extract_receipt_info(image_b64):
    """
    Extract structured information from a receipt image using a language model.

    Args:
        image_b64 (str): Base64 encoded image data representing a receipt.

    Returns:
        dict: A dictionary containing the extracted receipt fields:
            - date (str or None)
            - amount (float or None)
            - vendor (str or None)
            - category (str or None)
    """
    prompt = f"""
You are an information extraction system.
Extract ONLY the following fields from the receipt image:

date: the receipt date as a string
amount: the total amount paid as it appears on the receipt
vendor: the merchant or vendor name
category: one of [{", ".join(CATEGORIES)}]

Return EXACTLY one JSON object with these four keys and NOTHING ELSE.
Do not include explanations, comments, or formatting.
Do not wrap the JSON in markdown.
If a field cannot be determined, use null.

The output must be valid JSON.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        seed=43,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_b64}"
                        },
                    },
                ],
            }
        ],
    )

    data = json.loads(response.choices[0].message.content)

    if "amount" in data:
        data["amount"] = sanitize_amount(data["amount"])

    return data

