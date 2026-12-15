def merge_intervals(intervals):
    if not isinstance(intervals, list):
        raise ValueError("expected a list")
    for interval in intervals:
        if (
            not isinstance(interval, tuple)
            or len(interval) != 2
            or any(type(endpoint) is not int for endpoint in interval)
            or interval[0] >= interval[1]
        ):
            raise ValueError("invalid interval")

    intervals.sort()
    result = []
    for start, end in intervals:
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result
