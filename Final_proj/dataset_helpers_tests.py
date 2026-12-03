from dataset_helpers import (
    get_duplicate_id,
    get_gap_pairs,
    get_min_max_id,
    group_by_attributes,
    miss_count_dict,
)


def test_dataset_helpers():
    records = [
        {'name': 'Анна', 'birth_year': None},
        {'name': 'Иван', 'birth_year': 1980},
        {'name': 'Петр'},
    ]
    misses, miss_percent = miss_count_dict(records)
    assert misses == {'name': 0, 'birth_year': 1}
    assert miss_percent == {'name': '0.0%', 'birth_year': '50.0%'}

    records = [
        {'id': '12', 'prizes_relevant': [{'award_year': 2020}]},
        {
            'id': '2',
            'prizes_relevant': [{'award_year': 1902}, {'award_year': 1909}],
        },
    ]
    assert get_min_max_id(records) == ('2', '12', [1902, 1909], [2020])

    records = [{'id': '2'}, {'id': '9'}, {'id': '2'}, {'id': '2'}]
    assert get_duplicate_id(records) == {'2': 2}

    records = [{'id': '14'}, {'id': '9'}, {'id': '11'}, {'id': '10'}]
    assert get_gap_pairs(records) == [[11, 14]]

    records = [
        {'name': 'Анна', 'category_en': 'Physics'},
        {'name': 'Иван', 'category_en': 'Chemistry'},
        {'name': 'Мария', 'category_en': 'Physics'},
    ]
    valid = {
        ('Physics',): [records[0], records[2]],
        ('Chemistry',): [records[1]],
    }
    assert group_by_attributes(records, ['category_en']) == valid


if __name__ == '__main__':
    test_dataset_helpers()
