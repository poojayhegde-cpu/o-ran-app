def generate_a1_policy(insight):
    """
    Convert AI insight into A1 policy format
    """

    if insight["issue"] == "High congestion risk":
        policy = {
            "policy_type": "traffic_steering",
            "action": "offload_traffic",
            "target_cell": insight["cell_id"],
            "priority": "HIGH"
        }

    elif insight["issue"] == "Anomaly detected":
        policy = {
            "policy_type": "fault_mitigation",
            "action": "trigger_sonar_check",
            "target_cell": insight["cell_id"],
            "priority": "CRITICAL"
        }

    else:
        policy = {
            "policy_type": "no_action",
            "action": "monitor",
            "target_cell": insight["cell_id"],
            "priority": "LOW"
        }

    return policy