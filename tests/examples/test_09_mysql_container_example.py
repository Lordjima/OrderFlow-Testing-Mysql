import pytest

mysql_connector = pytest.importorskip("mysql.connector")
pytest.importorskip("testcontainers.mysql")
from testcontainers.mysql import MySqlContainer

from app.db.user_repository import UserRepository


@pytest.mark.integration
def test_user_repository_with_real_mysql_container():
    with MySqlContainer("mysql:8.0") as mysql:
        connection = mysql_connector.connect(
            host=mysql.get_container_host_ip(),
            port=int(mysql.get_exposed_port(3306)),
            user=mysql.username,
            password=mysql.password,
            database=mysql.dbname,
        )

        repo = UserRepository(connection)
        repo.create_table()
        repo.save("Alice")

        rows = repo.find_all()

        assert rows == [("Alice",)]
        connection.close()
