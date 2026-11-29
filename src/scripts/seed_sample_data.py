import os
from pathlib import Path
from sqlalchemy import text
from src.scripts.csv_loaders import load_spare_parts_from_csv
from src.database import session_maker, engine
from src.models import Base


base_dir = Path(os.path.abspath(__file__)).parent
file_path = base_dir / "sample_items.csv"

with engine.connect() as connection:
    connection.execute(text("CREATE EXTENSION IF NOT EXISTS pg_trgm;"))
    connection.commit()
print("Расширение pg_trgm проверено/создано.")

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
print("Таблицы успешно созданы в базе данных.")

with session_maker() as session:
    load_spare_parts_from_csv(file_path=str(file_path), session=session)
    session.commit()

print("SAMPLE DATA LOADED")