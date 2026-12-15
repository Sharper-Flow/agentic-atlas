def merge_intervals(intervals):
    if not isinstance(intervals, list):
        raise ValueError("expected a list")
    for interval in intervals:
        if (
            not isinstance(interval, tuple)
            or len(interval) != 2
            or any(not isinstance(endpoint, int) for endpoint in interval)
            or interval[0] >= interval[1]
        ):
            raise ValueError("invalid interval")

    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result
