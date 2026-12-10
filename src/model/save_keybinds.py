
import json

KEYBINDS_PATH = "keybinds.json"

success_message = "Success - Keybinds saved."
permission_error = "Error - Missing permission to write to file."
filesystem_error = "Error - Filesystem error."
type_error = "Error - Cannot serialize to JSON."


file_not_found = "Error - Unable to open file."
file_format = "Error - Unable to validate file format."


def write_keybinds(instance_keybinds):  # instance_keybinds has to be a dictionary
    try:
        with open(KEYBINDS_PATH, "w", encoding="utf-8") as target_json:
            json.dump(instance_keybinds, target_json)
            return success_message, None
    
    except PermissionError:
        return None, permission_error
    except OSError:
        return None, filesystem_error
    except TypeError:
        return None, type_error


def read_keybinds():
    '''src: Assignment 2 - HarborFlow Port Intelligence Console (Group Jon)'''

    try:
        with open(KEYBINDS_PATH, "r", encoding="utf-8") as target_json:
            target = json.load(target_json)

    except FileNotFoundError:
        return None, file_not_found
    except json.JSONDecodeError:
        return None, file_format

    return target, None

