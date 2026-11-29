import csv
from sqlalchemy import insert, text
from sqlalchemy.orm import Session
from src.models import SparePartsItemOrm


def load_spare_parts_from_csv(file_path: str, session: Session):
    with open(file_path, mode="r", encoding="utf-8") as f:
        records = []
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
        if records:
            session.execute(
                insert(SparePartsItemOrm),
                records
            )
            session.commit()

        table_name = SparePartsItemOrm.__table__.name

        session.execute(
            text(f"SELECT setval(pg_get_serial_sequence('{table_name}', 'id'), COALESCE(max(id), 1)) FROM {table_name};")
        )
        session.commit()

def recreate_csv():
    # script for csv preparing for spare parts import
    import re
    with open("test_items.csv", mode="r", encoding="utf-8") as f:
        records = []
        reader = csv.DictReader(f)
        pattern = r"^([^\d]+)\s(.+)$"
        for row in reader:
            match = re.match(pattern, row['name'])
            if match:
                name, item_no = match.groups()
                row['name'] = name.translate(str.maketrans("", "", '",'))
                row['item_no'] = item_no.translate(str.maketrans("", "", '"'))
                records.append(row)

    fieldnames = ["name", "item_no"]

    with open("test_items2.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(records)
