import pymysql
from django.db.backends.base.base import BaseDatabaseWrapper

pymysql.install_as_MySQLdb()

# Permite usar MySQL 8.0.x en desarrollo local con Django 6.x
BaseDatabaseWrapper.check_database_version_supported = lambda self: None