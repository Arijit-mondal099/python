import json

FILE_NAME = "youtube.txt"

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_data(videos):
    with open(FILE_NAME, 'w') as file:
        json.dump(videos, file)

def list_all_videos(videos):
    if len(videos) > 0:
        print()
        for idx, video in enumerate(videos):
            print(
                f"{idx + 1}: title {video.get("title")}, length {video.get("length")} and url {video.get("url")} -", 
                f"{"Complited" if video.get("is_complited") else "Not complited"}"
            )
    else:
        print("\nVideos not added yet!")

def add_video(videos):
    title = input("\nVideo title: ")
    length = input("Video length: ")
    url = input("Video url: ")
    
    if not title or not length or not url:
        print("\nAll fields are required!")
    else:
        videos.append({ 
            "title": title, 
            "length": length, 
            "url": url, 
            'is_complited': False 
        })
        save_data(videos)

def update_video(videos):
    list_all_videos(videos)
    try:
        idx = int(input("\nEnter video number do you want to update: "))
    except ValueError:
        print("\nOops invalid video number")
        return
    
    if idx <= 0 or idx > len(videos):
        print("\nOops invalid video number!")
    else:
        title = input("\nVideo title: ")
        length = input("Video length: ")
        url = input("Video url: ")
        
        if title:
            videos[idx-1]["title"] = title
        if length:
            videos[idx-1]["length"] = length
        if url:
            videos[idx-1]["url"] = url
        
        save_data(videos)
        
def toggle_complite(videos):
    list_all_videos(videos)
    try:
        idx = int(input("\nEnter a video number for toggle complite: "))
    except ValueError:
        print("\nInvalid video number!")
        return
    
    if idx <= 0 or idx > len(videos):
        print("\nInvalid video number!")
    else:
        videos[idx-1]["is_complited"] = not videos[idx-1]["is_complited"]
        save_data(videos)

def delete_video(videos):
    list_all_videos(videos)
    try:
        idx = int(input("\nEnter video number do you want to delete: "))
    except ValueError:
        print("\nOops invalid video number!")
        return
    
    if idx <= 0 or idx > len(videos):
        print("\nOops invalid video number!")
    else:
        videos.pop(idx-1)
        save_data(videos)

def main():
    videos = load_data()
    
    while True:
        print("\nYoutube Videos Manager")
        print("1: List all videos")
        print("2: Add a video")
        print("3: Update a video")
        print("4: Toggle complite a video")
        print("5: Delete a video")
        print("q: exit!")
        
        print()
        choice = input("Choice: ")
        
        match choice:
            case "1":
                list_all_videos(videos)
            case "2":
                add_video(videos)
            case "3":
                update_video(videos)
            case "4":
                toggle_complite(videos)
            case "5":
                delete_video(videos)
            case "q":
                print("\nCatch you later!")
                break
            case _:
                print("\nOops invalid choice!")

if __name__ == "__main__":
    main()
