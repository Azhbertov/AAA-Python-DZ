from aggregations import agregate_field, count_unique, get_top_records


def test_aggregations():
    records = [
        {'age_first_award': 30},
        {'age_first_award': 45},
        {'age_first_award': 75},
    ]
    valid = {'count': 3, 'mean': 50, 'median': 45, 'max': 75}

    assert agregate_field(records, 'age_first_award') == valid
    assert get_top_records(records, 'age_first_award', 2) == [
        records[2], records[1]
    ]

    records = [{'id': '2'}, {'id': '9'}, {'id': '2'}]
    assert count_unique(records, 'id') == 2
    assert count_unique([], 'id') == 0


if __name__ == '__main__':
    test_aggregations()
