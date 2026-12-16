
class PropertyUtil:

    @staticmethod
    def get_property_string(file_name="db.properties"):
        properties = {}

        with open(file_name, "r") as file:
            for line in file:
                line = line.strip()

                if line and not line.startswith("#"):
                    key, value = line.split("=", 1)
                    properties[key.strip()] = value.strip()

        return properties
