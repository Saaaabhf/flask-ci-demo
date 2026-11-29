# Крок 4: дописати в кінець app/routes.py (без тестів)


@bp.get("/api/stats")
def stats():
    values = request.args.getlist("v", type=float)
    if not values:
        return jsonify(error="Немає значень"), 400
    mean = sum(values) / len(values)
    if len(values) > 1:
        var = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    else:
        var = 0.0
    return jsonify(count=len(values), mean=mean,
                   min=min(values), max=max(values), variance=var)
