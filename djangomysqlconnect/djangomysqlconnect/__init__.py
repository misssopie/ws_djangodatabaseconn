import pymysql

# Patch version to bypass Django's mysqlclient version check
pymysql.version_info = (2, 2, 1, "final", 0)
pymysql.__version__ = "2.2.1"

pymysql.install_as_MySQLdb()

# Bypass MariaDB version check for XAMPP compatibility
import django.db.backends.mysql.base as mysql_base
original_check = mysql_base.DatabaseWrapper.check_database_version_supported

def patched_check(self):
    pass

mysql_base.DatabaseWrapper.check_database_version_supported = patched_check
