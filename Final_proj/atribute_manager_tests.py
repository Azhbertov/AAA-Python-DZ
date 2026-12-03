from atribute_manager import add_attribute


def test_atribute_manager():
    records = [{'award_year': 1975}, {'award_year': 2001}]
    result = add_attribute(
        records, 'decade', lambda record: record['award_year'] // 10 * 10
    )

    assert result == [
        {'award_year': 1975, 'decade': 1970},
        {'award_year': 2001, 'decade': 2000},
    ]
    assert records == [{'award_year': 1975}, {'award_year': 2001}]


if __name__ == '__main__':
    test_atribute_manager()
