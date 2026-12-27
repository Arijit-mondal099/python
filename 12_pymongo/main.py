import pymongo
from bson import ObjectId

mongodb_url = "mongodb+srv://arijitm717_db_user:JaOx40qNwEUw3jfq@cluster0.jtypi7h.mongodb.net/"
client = pymongo.MongoClient(mongodb_url)
db = client["youtube_manager"]
videos_collection = db["videos"]

def list_all_videos():
    try:
        videos = videos_collection.find()
        for video in videos:
            print(video)
    except Exception:
        print("\nSomething went wrong :(")

def add_video():
    title = input("\nVideo title: ")
    length = input("Video length: ")
    url = input("Video url: ")
    
    if not title or not length or not url:
        print("\nAll fields are required!")
        return
    
    try:
        videos_collection.insert_one({ "title": title, "length": length, "url": url })
    except Exception:
        print("\nSomething went wrong :(")
        
def update_video():
    list_all_videos()
    
    try:
        res = input("\nEnter video ID do you want to update: ").strip()
        id = ObjectId(res)
    except ValueError:
        print("\nInvalid video ID!")
        return

    try:
        video = videos_collection.find_one({ "_id": id })
        
        if not video:
            print(f"\nVideo not found with ID {id}!")
            return
        
        title = video["title"]
        length = video["length"]
        url = video["url"]
        
        print("\nIf you want to skip update any field then hit 'enter'!")
        new_title = input("Enter new title: ")
        new_length = input("Enter new length: ")
        new_url = input("Enter new url: ")
        
        if not new_title:
            new_title = title
        if not new_length:
            new_length = length
        if not new_url:
            new_url = url
        
        videos_collection.update_one(
            {"_id": id},
            {
                "$set": {
                    "title": new_title,
                    "length": new_length,
                    "url": new_url
                }
            }
        )

        print("\nVideo updated successfully!")
    except Exception:
        print("\nSomething went wrong :(")

def delete_video():
    list_all_videos()
    
    try:
        res = input("\nEnter video ID do you want to update: ").strip()
        id = ObjectId(res)
    except ValueError:
        print("\nInvalid video ID!")
        return
    
    try:
        video = videos_collection.find_one({ "_id": id })
        
        if not video:
            print(f"\nVideo not found with ID {id}!")
            return
        
        videos_collection.delete_one({ "_id": id })
    except Exception:
        print("\nSomething went wrong :(")

def main():
    while True:
        print("\nYoutube Videos Manager")
        print("1: List all videos")
        print("2: Add a video")
        print("3: Update a video")
        print("4: Delete a video")
        print("q: exit!")
        
        print()
        choice = input("Choice: ")
        
        match choice:
            case "1":
                list_all_videos()
            case "2":
                add_video()
            case "3":
                update_video()
            case "4":
                delete_video()
            case "q":
                print("\nCatch you later!")
                break
            case _:
                print("\nOops invalid choice!")
    
if __name__ == "__main__":
    main()
