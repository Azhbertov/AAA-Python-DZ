def add_attribute(data, field, calculate):
    result = []
    for record in data:
        new_record = record.copy()
        new_record[field] = calculate(record)
        result.append(new_record)
    return result
