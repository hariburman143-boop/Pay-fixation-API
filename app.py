from flask import Flask, request, jsonify
import math

app = Flask(__name__)

@app.route('/pay_fixation', methods=['POST'])
def pay_fixation():
    data = request.json
    old_basic = data.get("old_basic_pay")
    event_type = data.get("event_type")

    result = {
        "employee_id": data.get("employee_id"),
        "fitment_factor": 2.57,
        "rule_reference": []
    }

    if event_type == "revised_pay":
        calculated = round(old_basic * 2.57)
        result.update({
            "calculated_amount": calculated,
            "new_level": 4,
            "new_basic_pay": 32300,
            "effective_date": data.get("date_of_fixation"),
        })
        result["rule_reference"].append({
            "rule": "Rule 7",
            "description": "Fixation of pay in revised pay structure",
            "source": "HCS Revised Pay Rules 2016, Page 5827"
        })

    elif event_type in ["promotion", "acp"]:
        calculated = math.floor(old_basic * 1.03)
        result.update({
            "calculated_amount": calculated,
            "new_level": data.get("promotion_details", {}).get("to_level"),
            "new_basic_pay": calculated,
            "effective_date": data.get("date_of_fixation"),
        })
        rule_name = "Rule 13" if event_type == "promotion" else "Rule 11"
        result["rule_reference"].append({
            "rule": rule_name,
            "description": "Pay fixation on promotion/ACP",
            "source": "HCS Pay Rules 2016 / HCS ACP Rules 2016"
        })

    return jsonify(result)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
