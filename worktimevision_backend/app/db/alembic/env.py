# alembic/env.py
import os
import sys
from logging.config import fileConfig
from sqlalchemy import create_engine, pool
from alembic import context
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))
# Добавляем корневую директорию проекта в PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
# Импортируем метаданные наших моделей
from app.db.models import Base
from app.db.database import DATABASE_URL_BACKUP, DATABASE_URL_ALTER, DATABASE_URL


# Это объект конфигурации Alembic
config = context.config

# Настраиваем логгер
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Устанавливаем целевую метаданную
target_metadata = Base.metadata

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
        compare_server_default=True,
        include_schemas=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = config.attributes.get("connection", None)
    
    if connectable is None:
        # Создаем соединение с базой данных
        try:
            connectable = create_engine(
                DATABASE_URL,
                poolclass=pool.NullPool
            )
        except:
            connectable = create_engine(
                DATABASE_URL_BACKUP,
                poolclass=pool.NullPool
            )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True,
            include_schemas=True
        )

        with context.begin_transaction():
            context.run_migrations()

# Определяем способ запуска миграций
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()