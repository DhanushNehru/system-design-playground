"""Three cache strategies: cache-aside, write-through, write-back."""
from typing import Dict, Optional


class Store:
    """A pretend database that counts how often it is touched."""

    def __init__(self) -> None:
        self.data: Dict[str, str] = {}
        self.writes = 0


class CacheAside:
    """The app checks the cache, and on a miss loads from the database and fills the cache."""

    def __init__(self, db: Store) -> None:
        self.db, self.cache = db, {}

    def read(self, key: str) -> Optional[str]:
        if key not in self.cache:
            value = self.db.data.get(key)
            if value is not None:
                self.cache[key] = value
        return self.cache.get(key)


class WriteThrough:
    """Every write goes to the cache and the database together. Safe, but each write is slower."""

    def __init__(self, db: Store) -> None:
        self.db, self.cache = db, {}

    def write(self, key: str, value: str) -> None:
        self.cache[key] = value
        self.db.data[key] = value
        self.db.writes += 1


class WriteBack:
    """Writes land in the cache first and reach the database later in a batch.
    Fast, but data written since the last flush is lost if the cache crashes."""

    def __init__(self, db: Store) -> None:
        self.db, self.cache, self.dirty = db, {}, set()

    def write(self, key: str, value: str) -> None:
        self.cache[key] = value
        self.dirty.add(key)

    def flush(self) -> None:
        for key in sorted(self.dirty):
            self.db.data[key] = self.cache[key]
            self.db.writes += 1
        self.dirty.clear()


if __name__ == "__main__":
    db = Store()
    wt = WriteThrough(db)
    for i in range(5):
        wt.write("counter", str(i))
    print("Write-through: 5 updates ->", db.writes, "database writes")

    db2 = Store()
    wb = WriteBack(db2)
    for i in range(5):
        wb.write("counter", str(i))
    print("Write-back before flush:", db2.writes, "database writes (risky if we crash now)")
    wb.flush()
    print("Write-back after flush :", db2.writes, "database write, value =", db2.data["counter"])

    db3 = Store()
    db3.data["user:1"] = "Ana"
    ca = CacheAside(db3)
    print("Cache-aside first read :", ca.read("user:1"), "(from database, now cached)")
    print("Cache-aside second read:", ca.read("user:1"), "(from cache)")
