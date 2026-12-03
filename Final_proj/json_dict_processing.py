def extract_nested_value(obj, keys):
    if not keys:
        return obj
    if isinstance(obj, dict) and keys[0] in obj:
        return extract_nested_value(obj[keys[0]], keys[1:])
    else:
        return None


def process_dictionary_with_config(dictionary, config):
    result = {}
    for name, path in config.items():
        if isinstance(path, list):
            value = extract_nested_value(dictionary, path)
        else:
            value = extract_nested_value(dictionary, path[0])
            if value is not None:
                value = path[1](value)
        result[name] = value
    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    result = []
    for dictionary in list_of_dicts:
        prepared_dict = process_dictionary_with_config(dictionary, config)
        result.append(prepared_dict)
    return result


def create_processor(config, list_processor=False):
    def processor(dicts):
        if list_processor:
            return process_list_of_dicts_with_config(dicts, config)
        else:
            return process_dictionary_with_config(dicts, config)
    return processor
