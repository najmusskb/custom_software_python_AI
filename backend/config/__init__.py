import pymysql

# Make Django's MySQL backend accept the pure-python PyMySQL driver.
pymysql.version_info = (1, 4, 3, "final", 0)
pymysql.install_as_MySQLdb()
