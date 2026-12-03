def miss_count_dict(data):
    misses = {}
    counts = {}
    for laureate in data:
        for key, value in laureate.items():
            if key not in counts:
                misses[key] = 0
                counts[key] = 0
            counts[key] += 1
            if value is None:
                misses[key] += 1
    miss_percent = {}
    for key in misses:
        percent = round(misses[key] / counts[key] * 100, 3)
        miss_percent[key] = str(percent) + '%'

    return misses, miss_percent


def get_min_max_id(data):
    min_laureate = min(data, key=lambda laureate: int(laureate['id']))
    max_laureate = max(data, key=lambda laureate: int(laureate['id']))
    min_laureate_year = []
    max_laureate_year = []
    for dict_ in min_laureate['prizes_relevant']:
        if 'award_year' in dict_:
            min_laureate_year.append(dict_['award_year'])
    for dict_ in max_laureate['prizes_relevant']:
        if 'award_year' in dict_:
            max_laureate_year.append(dict_['award_year'])
    return (
        min_laureate['id'],
        max_laureate['id'],
        min_laureate_year,
        max_laureate_year,
    )


def get_duplicate_id(data):
    set_ = set()
    duplicates_id = dict()
    for laureate in data:
        id = laureate['id']
        if id not in set_:
            set_.add(id)
        else:
            if id not in duplicates_id:
                duplicates_id[id] = 1
            else:
                duplicates_id[id] += 1
    return duplicates_id


def get_gap_pairs(data):
    ids = []
    for laureate in data:
        ids.append(int(laureate['id']))
    ids = sorted(ids)
    gap_pairs = []
    for i in range(len(ids) - 1):
        if ids[i + 1] - ids[i] > 1:
            gap_pairs.append([ids[i], ids[i + 1]])
    return gap_pairs


def group_by_attributes(data, attributes):
    groups = {}
    for record in data:
        values = []
        for attribute in attributes:
            values.append(record[attribute])
        key = tuple(values)
        if key not in groups:
            groups[key] = []
        groups[key].append(record)
    return groups
