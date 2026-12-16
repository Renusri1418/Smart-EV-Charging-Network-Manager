
import pyodbc
from util.property_util import PropertyUtil


class DBConnection:

    @staticmethod
    def get_connection():
        properties = PropertyUtil.get_property_string()

        connection_string = (
            f"DRIVER={{{properties['driver']}}};"
            f"SERVER={properties['server']};"
            f"DATABASE={properties['database']};"
            f"Trusted_Connection={properties['trusted_connection']};"
            f"TrustServerCertificate={properties['trust_server_certificate']};"
        )

        return pyodbc.connect(connection_string)
