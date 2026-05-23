def respond(is_attack, confidence):
    if (confidence > 0.50 and confidence < 0.85):
        return {
            "IP_Status": "Flagged",
            "Action": "Rate Limited (Simulated)",
            "Confidence": confidence
        }
    elif (confidence >= 0.85):
        return {
            "IP_Status": "Flagged",
            "Action": "Blocked (Simulated)",
            "Confidence": confidence
        }
    else :
        return {
            "IP_Status": "Normal", 
            "Action": "Allowed",
            "Confidence": confidence
        }
