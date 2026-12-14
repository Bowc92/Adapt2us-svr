"""Local authorized-camera metadata and recording catalog, no device access."""
import sqlite3
from datetime import datetime,timezone
from contextlib import closing
class Catalog:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS cameras(scope TEXT,id TEXT,label TEXT,PRIMARY KEY(scope,id))")
            db.execute("CREATE TABLE IF NOT EXISTS recordings(scope TEXT,camera TEXT,id TEXT,utc TEXT,digest TEXT,PRIMARY KEY(scope,camera,id))")
    def register(self,scope,id,label,authorized=False):
        if authorized is not True: raise PermissionError("Authorized camera required")
        if not all(isinstance(x,str) and x.strip() for x in (scope,id,label)): raise ValueError("Invalid metadata")
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("INSERT INTO cameras VALUES(?,?,?)",(scope,id,label))
    def index(self,scope,camera,id,digest):
        if not isinstance(digest,str) or len(digest)!=64 or any(x not in "0123456789abcdef" for x in digest): raise ValueError("SHA-256 required")
        with closing(sqlite3.connect(self.path)) as db,db:
            if not db.execute("SELECT 1 FROM cameras WHERE scope=? AND id=?",(scope,camera)).fetchone(): raise PermissionError("Camera outside scope")
            db.execute("INSERT INTO recordings VALUES(?,?,?,?,?)",(scope,camera,id,datetime.now(timezone.utc).isoformat(),digest))
    def list(self,scope,camera):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT id,utc,digest FROM recordings WHERE scope=? AND camera=? ORDER BY utc,id",(scope,camera)).fetchall()
