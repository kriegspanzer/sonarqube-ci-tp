def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["min"] = min(sales) if sales else 0
    result["max"] = max(sales) if sales else 0
    result["range"] = result["max"] - result["min"]
    result["positive"] = len([x for x in sales if x > 0])
    result["negative"] = len([x for x in sales if x < 0])
    result["zero"] = len([x for x in sales if x == 0])
    result["label"] = f"{result['count']} items"
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["min"] = min(purchases) if purchases else 0
    result["max"] = max(purchases) if purchases else 0
    result["range"] = result["max"] - result["min"]
    result["positive"] = len([x for x in purchases if x > 0])
    result["negative"] = len([x for x in purchases if x < 0])
    result["zero"] = len([x for x in purchases if x == 0])
    result["label"] = f"{result['count']} items"
    return result