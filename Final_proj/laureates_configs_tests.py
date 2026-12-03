from laureates_configs import process_year, person_processor, org_processor


def test_laureates_configs():
    assert process_year('1948-00-00') == 1948

    person_process = person_processor()
    test_person = {
        'id': '745',
        'knownName': {'en': 'A. Michael Spence'},
        'gender': 'male',
        'birth': {
            'date': '1943-11-07',
            'place': {
                'country': {'en': 'USA'},
                'countryNow': {'en': 'USA'},
            },
        },
        'nobelPrizes': [{
            'prizeAmount': 10000000,
            'prizeAmountAdjusted': 15547541,
            'awardYear': '2001',
            'category': {'en': 'Economic Sciences'},
            'prizeStatus': 'received',
            'motivation': {'en': 'For research in economics.'},
        }],
    }
    valid_person = {
        'id': '745',
        'name': 'A. Michael Spence',
        'gender': 'male',
        'birth_year': 1943,
        'country_birth': 'USA',
        'country_now': 'USA',
        'prizes_relevant': [{
            'prize_amount': 10000000,
            'prize_amount_adjusted': 15547541,
            'award_year': 2001,
            'category_en': 'Economic Sciences',
            'prize_status': 'received',
            'motivation_en': 'For research in economics.',
        }]
    }
    assert person_process(test_person) == valid_person

    org_process = org_processor()
    test_org = {
        'id': '509',
        'orgName': {'en': 'American Friends Service Committee'},
        'founded': {
            'date': '1917-00-00',
            'place': {
                'country': {'en': 'USA'},
                'countryNow': {'en': 'USA'},
            },
        },
        'nobelPrizes': [{
            'prizeAmount': 146115,
            'prizeAmountAdjusted': 3685518,
            'awardYear': '1947',
            'category': {'en': 'Peace'},
            'prizeStatus': 'received',
        }],
    }
    valid_org = {
        'id': '509',
        'name': 'American Friends Service Committee',
        'founded_year': 1917,
        'country_founded': 'USA',
        'country_now': 'USA',
        'prizes_relevant': [{
            'prize_amount': 146115,
            'prize_amount_adjusted': 3685518,
            'award_year': 1947,
            'category_en': 'Peace',
            'prize_status': 'received',
            'motivation_en': None,
        }]
    }
    assert org_process(test_org) == valid_org


if __name__ == '__main__':
    test_laureates_configs()
