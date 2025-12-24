from pymongo import MongoClient
from pymongo.errors import PyMongoError

def get_collection():

    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["cat_db"]
        return db["cats"]
    except PyMongoError as e:
        print(f"Помилка підключення до MongoDB: {e}")
        raise

def create_cat(name: str, age: int, features: list):

    collection = get_collection()
    try:
        collection.insert_one({
            "name": name,
            "age": age,
            "features": features
        })
        print(f"Кіт {name} успішно доданий")
    except PyMongoError as e:
        print(f"Помилка додавання кота: {e}")

def read_all_cats():

    collection = get_collection()
    try:
        cats = collection.find()
        for cat in cats:
            print(cat)
    except PyMongoError as e:
        print(f"Помилка читання даних: {e}")


def read_cat_by_name(name: str):

    collection = get_collection()
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кота з ім'ям '{name}' не знайдено")
    except PyMongoError as e:
        print(f"Помилка пошуку кота: {e}")

def update_cat_age(name: str, new_age: int):

    collection = get_collection()
    try:
        result = collection.update_one(
            {"name": name},
            {"$set": {"age": new_age}}
        )
        if result.matched_count:
            print(f"Вік кота {name} оновлено")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено")
    except PyMongoError as e:
        print(f"Помилка оновлення віку: {e}")


def add_cat_feature(name: str, feature: str):

    collection = get_collection()
    try:
        result = collection.update_one(
            {"name": name},
            {"$push": {"features": feature}}
        )
        if result.matched_count:
            print(f"Характеристику додано коту {name}")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено")
    except PyMongoError as e:
        print(f"Помилка додавання характеристики: {e}")


def delete_cat_by_name(name: str):

    collection = get_collection()
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count:
            print(f"Кота {name} видалено")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено")
    except PyMongoError as e:
        print(f"Помилка видалення кота: {e}")


def delete_all_cats():

    collection = get_collection()
    try:
        result = collection.delete_many({})
        print(f"Видалено {result.deleted_count} записів")
    except PyMongoError as e:
        print(f"Помилка очищення колекції: {e}")


if __name__ == "__main__":
    create_cat("barsik", 3, ["ходить в капці", "дає себе гладити", "рудий"])
    read_all_cats()
    read_cat_by_name("barsik")
    update_cat_age("barsik", 4)
    add_cat_feature("barsik", "любить рибу")
    delete_cat_by_name("barsik")
