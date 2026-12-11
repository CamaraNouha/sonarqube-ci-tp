def summarize_sales(sales):
    values = list(sales)
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["positive"] = len([v for v in values if v > 0])
    result["negative"] = len([v for v in values if v < 0])
    result["zero"] = len([v for v in values if v == 0])
    result["above_average"] = len([v for v in values if v > result["average"]])
    result["below_average"] = len([v for v in values if v < result["average"]])
    return result


def summarize_purchases(purchases):
    values = list(purchases)
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["positive"] = len([v for v in values if v > 0])
    result["negative"] = len([v for v in values if v < 0])
    result["zero"] = len([v for v in values if v == 0])
    result["above_average"] = len([v for v in values if v > result["average"]])
    result["below_average"] = len([v for v in values if v < result["average"]])
    return result