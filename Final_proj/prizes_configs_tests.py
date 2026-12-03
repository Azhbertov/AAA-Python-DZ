from prizes_configs import prize_processor


def test_prize_processor():
    prize_process = prize_processor()
    valid_raw = [{
        'prize_amount': 10000000,
        'prize_amount_adjusted': 15547541,
        'award_year': 2001,
        'category_en': 'Economic Sciences',
        'prize_status': 'received',
        'motivation_en': 'For research in economics.',
    }]
    test_raw = [{
        'prizeAmount': 10000000,
        'prizeAmountAdjusted': 15547541,
        'awardYear': '2001',
        'category': {'en': 'Economic Sciences'},
        'prizeStatus': 'received',
        'motivation': {'en': 'For research in economics.'},
    }]
    assert prize_process(test_raw) == valid_raw
    assert prize_process([]) == []


if __name__ == '__main__':
    test_prize_processor()
