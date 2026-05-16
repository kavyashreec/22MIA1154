from datetime import datetime


priority_weights = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}


def calculate_priority(notification):

    type_score = priority_weights.get(notification["Type"], 0)

    current_time = datetime.now()

    notification_time = datetime.strptime(
        notification["Timestamp"],
        "%Y-%m-%d %H:%M:%S"
    )

    time_difference = (
        current_time - notification_time
    ).total_seconds()

    recency_score = max(0, 100000 - time_difference)

    final_score = (type_score * 100000) + recency_score

    return final_score