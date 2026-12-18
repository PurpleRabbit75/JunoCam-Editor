


def validate_ops(operations: list[dict[str, str]]):
    '''
    Ensure that the input has been formatted correctly
    '''

    # example_input = [{'push_red': 20}, {'push_green': -30}, {'scale_blue': 4}]

    valid_keys = [
        "push_red",
        "push_green",
        "push_blue",
        "scale_red",
        "scale_green",
        "scale_blue"
    ]

    for entry in operations:
        key, value = next(iter(entry.items())) # Pop the key and value out of the entry dict
  
        if (type(key) != str): # Key must be a string
            raise TypeError(f"Invalid type: {{key, value}}. Key must be a string.")
        
        if (type(value) != int and type(value) != float): # Values must be ints or floats
            raise TypeError(f"Invalid type: {{key, value}}. Value must be an int or a float.")
        
        if key not in valid_keys: # Check that only valid options have been submitted
            raise ValueError(f"Invalid operation: {key}. Valid operations are: {valid_keys}.")

    return True



def translate_ops(operations: list[dict[str, str]]):
    '''
    Translate the dict of operations into a valid Python string
    '''

    if validate_ops(operations):
        command_block = ""

        for entry in operations:
            key, value = next(iter(entry.items())) # Pop the key and value out of the entry dict
            command_block = command_block + f"l = {key}(l, {value})\n"

        return command_block
    else:
        raise ValueError(f"Invalid format: {operations}.")



# example = [{'push_red': 20}, {'push_green': -30}, {'scale_blue': 4}]
# print(validate_ops(example))
# print(translate_ops(example))