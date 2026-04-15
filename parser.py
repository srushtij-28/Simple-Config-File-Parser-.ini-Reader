import configparser

config = configparser.ConfigParser()

filename = input("Enter config file name: ")

try:
    config.read(filename)

    print("\nParsed Config:\n")

    for section in config.sections():
        for key in config[section]:
            value = config[section][key]
            print(f"{section}.{key} = {value}")

except Exception as e:
    print("Error:", e)
