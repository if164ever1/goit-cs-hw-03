from pymongo import MongoClient
from pymongo.errors import PyMongoError

client = MongoClient('mongodb://localhost:27017/')
db = client['cats_db']
collection = db['cats']

def read_all_records():
    try:
        cats = list(collection.find())
        for cat in cats:
            print(cat)
    except PyMongoError as e:
        print(f"Помилка: {e}")

def read_cat_by_name(name):
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кіт з ім'ям {name} не знайдений")
    except PyMongoError as e:
        print(f"Помилка: {e}")

def update_cat_age(name, new_age):
    try:
        result = collection.update_one(
            {"name": name},
            {"$set": {"age": new_age}}
        )
        if result.modified_count:
            print(f"Вік кота {name} оновлено")
        else:
            print(f"Кіт з ім'ям {name} не знайдений")
    except PyMongoError as e:
        print(f"Помилка: {e}")

def add_cat_feature(name, feature):
    try:
        result = collection.update_one(
            {"name": name},
            {"$push": {"features": feature}}
        )
        if result.modified_count:
            print(f"Характеристику додано до кота {name}")
        else:
            print(f"Кіт з ім'ям {name} не знайдений")
    except PyMongoError as e:
        print(f"Помилка: {e}")

def delete_cat_by_name(name):
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count:
            print(f"Кота {name} видалено")
        else:
            print(f"Кіт з ім'ям {name} не знайдений")
    except PyMongoError as e:
        print(f"Помилка: {e}")

def delete_all_cats():
    try:
        collection.delete_many({})
        print("Всі записи видалено")
    except PyMongoError as e:
        print(f"Помилка: {e}")

if __name__ == "__main__":
    collection.insert_one({
        "name": "barsik",
        "age": 3,
        "features": ["ходить в капці", "дає себе гладити", "рудий"]
    })
    
    read_all_records()
    read_cat_by_name("barsik")
    update_cat_age("barsik", 4)
    add_cat_feature("barsik", "любить спати")
    delete_cat_by_name("barsik")
    delete_all_cats()