from statistics import mean, median


def agregate_field(data, field):
    values = [record[field] for record in data]
    return {
        'count': len(values),
        'mean': mean(values),
        'median': median(values),
        'max': max(values),
    }


def get_top_records(data, field, n=5):
    sorted_records = sorted(
        data, key=lambda record: record[field], reverse=True
    )
    return sorted_records[:n]


def count_unique(data, field):
    return len({record[field] for record in data})
