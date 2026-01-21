import socket, json, os


def get_local_ip():
    # Get the local IP address
    try:
        local_ip = socket.gethostbyname(socket.gethostname())
        return local_ip
    except socket.error:
        return None


def read_config(config_path):
    with open(config_path, "r") as openfile:
        # Reading from json file
        json_object = json.load(openfile)
        return json_object


def check_config_exists(config_path):
    try:
        # Opening JSON file
        with open(config_path, "r") as openfile:
            # Reading from json file
            json_object = json.load(openfile)

        print("[+] Previous configuration found:")
        print(json_object)
        return True
    except FileNotFoundError:
        print("[-] Previous configuration not found, writing a new one.")
        return False
    except json.JSONDecodeError:
        print("[-] Error decoding JSON. Returning False.")
        return False


def format_url_to_wchar(url):
    # Convert URL to WCHAR array format
    wchar_array = ", ".join([f"'{char}'" for char in url]) + ", 0"
    return f"WCHAR URL[] = {{{wchar_array}}};"
