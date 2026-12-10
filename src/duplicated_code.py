def summarize_sales(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["min"] = min(values) if values else 0
    result["max"] = max(values) if values else 0
    result["range"] = result["max"] - result["min"]
    result["positive"] = len([x for x in values if x > 0])
    result["negative"] = len([x for x in values if x < 0])
    result["zero"] = len([x for x in values if x == 0])
    result["label"] = f"{result['count']} items"
    result["first"] = values[0] if values else 0
    result["last"] = values[-1] if values else 0
    result["sorted_values"] = sorted(values)
    result["unique"] = len(set(values))
    result["has_negative"] = any(x < 0 for x in values)
    result["all_positive"] = all(x > 0 for x in values)
    return result


def summarize_purchases(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["min"] = min(values) if values else 0
    result["max"] = max(values) if values else 0
    result["range"] = result["max"] - result["min"]
    result["positive"] = len([x for x in values if x > 0])
    result["negative"] = len([x for x in values if x < 0])
    result["zero"] = len([x for x in values if x == 0])
    result["label"] = f"{result['count']} items"
    result["first"] = values[0] if values else 0
    result["last"] = values[-1] if values else 0
    result["sorted_values"] = sorted(values)
    result["unique"] = len(set(values))
    result["has_negative"] = any(x < 0 for x in values)
    result["all_positive"] = all(x > 0 for x in values)
    return result