import pandas as pd
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

INSERT_DATA = False

df = pd.read_csv("portfolio_ericsson.csv", sep=',')

df.columns = df.columns.str.strip()

print("CSV read successfully. Here are the first few rows:")
print(df.head())
print("Columns detected:", df.columns.tolist())

engine = create_engine("sqlite:///radios.db")

Base = declarative_base()

class Radio(Base):
    __tablename__ = 'radios'
    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String)
    name = Column(String)
    product_number = Column(String)

Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

if INSERT_DATA:
    session = Session()

    for _, row in df.iterrows():
        radio = Radio(
            type=row['type'],
            name=row['name'],
            product_number=row['product_number']
        )
        session.add(radio)

    session.commit()
    print("Data successfully inserted into the database.")


## -------------------- Update --------------------

session = Session()
print("\nStarting update session...")
radio_to_update = session.query(Radio).filter_by(name="AIR 4435 B77D DC").first()
print("Queried radio for update:", radio_to_update)

if radio_to_update:
    radio_to_update.name = "AIR 4435 B77D DC - Updated"
    session.commit()
    print(f"Radio with id={radio_to_update.id} updated successfully!")
else:
    print("Radio not found to update.")
session.close()
print("Update session closed.")

# -------------------- Delete --------------------


session = Session()
print("\nStarting delete session...")

radio_to_delete = session.query(Radio).filter_by(name="AIR 4435 B77D DC - Updated").first()
print("Queried radio for deletion:", radio_to_delete)

if radio_to_delete:
    session.delete(radio_to_delete)
    session.commit()
    print(f"Radio with id={radio_to_delete.id} deleted successfully!")
else:
    print("Radio not found to delete.")
session.close()
print("Delete session closed.")