from database import Base, engine
from models.User import User
from models.Video import Video

print("Criando tabelas...")
Base.metadata.create_all(bind=engine)
print("Tabelas criadas com sucesso!")

from database import engine
print(engine.url)