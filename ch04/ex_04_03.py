from contextlib import closing
import sqlite3
import pandas as pd
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("create table t(b text, sku text)")
    db.execute("insert into t values "
               "('A','001'),('B','002')")
    sql = "select sku from t where b=?"
    d = pd.read_sql_query(sql, db, params=("A",))
    print(d.sku.iloc[0])
