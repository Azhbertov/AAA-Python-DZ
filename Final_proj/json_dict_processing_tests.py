from json_dict_processing import (
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
    create_processor
)


def test_json_dict_processing():
    film = {'title': {'ru': 'Дюна'}}
    assert extract_nested_value(film, ['title', 'ru']) == 'Дюна'
    assert extract_nested_value(film, ['title', 'de']) is None

    book = {'pages': '300'}
    config = {'page_count': (['pages'], int)}
    assert process_dictionary_with_config(book, config) == {'page_count': 300}
    assert process_dictionary_with_config({}, config) == {'page_count': None}

    book_list = [{'pages': '300'}, {'pages': '150'}]
    valid_books = [{'page_count': 300}, {'page_count': 150}]
    assert process_list_of_dicts_with_config(book_list, config) == valid_books
    assert process_list_of_dicts_with_config([], config) == []

    process_book_1 = create_processor(config)
    assert process_book_1(book) == {'page_count': 300}

    process_book_2 = create_processor(config, list_processor=True)
    assert process_book_2(book_list) == valid_books


if __name__ == '__main__':
    test_json_dict_processing()
