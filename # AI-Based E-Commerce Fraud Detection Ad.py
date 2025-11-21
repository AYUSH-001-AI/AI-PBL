# AI-Based E-Commerce Fraud Detection Advisor (Rule-Based System)

def detect_fraud(user, transaction, product, seller):
    risk = 0
    reasons = []

    # Rule 1: High-value unusual transaction
    if transaction["amount"] > 20000:
        risk += 2
        reasons.append("High-value transaction")

    # Rule 2: Multiple failed payments
    if transaction["failed_attempts"] >= 3:
        risk += 2
        reasons.append("Multiple failed payment attempts")

    # Rule 3: Very low product price (too good to be true)
    if product["price"] < 200:
        risk += 1
        reasons.append("Suspiciously low product price")

    # Rule 4: Low seller rating
    if seller["rating"] < 2.5:
        risk += 2
        reasons.append("Low-rated seller")

    # Rule 5: Poor product image quality
    if product["image_quality"] == "poor":
        risk += 1
        reasons.append("Low-quality product images")

    # Decide risk level
    if risk >= 4:
        risk_level = "HIGH"
        action = "Verify user account & review seller manually."
    elif risk >= 2:
        risk_level = "MEDIUM"
        action = "Monitor activity & verify product listing."
    else:
        risk_level = "LOW"
        action = "No action needed."

    return {
        "User": user["name"],
        "Risk Level": risk_level,
        "Reasons": reasons,
        "Recommended Action": action
    }


# ---------------------- SAMPLE DATA -------------------------

user = {
    "id": 101,
    "name": "Rohit Sharma",
    "location": "Delhi",
}

transaction = {
    "txn_id": 9001,
    "amount": 25000,
    "failed_attempts": 1
}

product = {
    "product_id": 501,
    "price": 150,
    "image_quality": "poor"
}

seller = {
    "seller_id": 77,
    "rating": 2.0
}

# ---------------------- RUN SYSTEM --------------------------

result = detect_fraud(user, transaction, product, seller)

# Print Result
print("----- FRAUD ANALYSIS REPORT -----")
print("User:", result["User"])
print("Risk Level:", result["Risk Level"])
print("Reasons:")
for r in result["Reasons"]:
    print(" -", r)
print("Recommended Action:", result["Recommended Action"])
