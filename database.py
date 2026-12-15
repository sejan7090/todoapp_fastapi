from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'
POSTGRES_DATABASE_URL = 'postgresql://postgres.mzwgqrovpuqgvnvqrpxa:todoapp123455@aws-0-ap-southeast-2.pooler.supabase.com:5432/postgres'
# MYSQL_DATABASE_URL = 'mysql+pymysql://root:admin@127.0.0.1:3306/Todos'


engine = create_engine(POSTGRES_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()
