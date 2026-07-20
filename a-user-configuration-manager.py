** start of main.py **

test_settings={
    'brightness':70,
    'theme':'dark',
    'notifications':'enabled'
}
key_value_pair=()
def add_setting(test_settings,key_value_pair):
    key=key_value_pair[0].lower()
    value=key_value_pair[1].lower()
    if key in test_settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    if key not in test_settings:
        test_settings.update({key:value})
        return f"Setting '{key}' added with value '{value}' successfully!"
def update_setting(test_settings,key_value_pair):
    key=key_value_pair[0].lower()
    value=key_value_pair[1].lower()
    if key in test_settings:
        test_settings[key]=value
        return f"Setting '{key}' updated to '{value}' successfully!"
    if key not in test_settings:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
def delete_setting(test_settings,key):
    key=key.lower()
    if key in test_settings:
        test_settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    if key not in test_settings:
        return f"Setting not found!"
def view_settings(test_settings):
    if not test_settings:
        return 'No settings available.'
    else:
        result='Current User Settings:\n'
        for key, value in test_settings.items():
         result +=f"{key.capitalize()}: {value}\n"
        return result
        



** end of main.py **

