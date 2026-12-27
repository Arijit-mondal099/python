import sqlite3

conn = sqlite3.connect("youtube.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS videos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        length TEXT NOT NULL,
        url TEXT NOT NULL,
        is_complited BOOLEAN DEFAULT FALSE
    )               
""")

def list_all_videos():
    try:
        videos = cursor.execute("""
            SELECT * FROM videos
        """).fetchall()

        if not videos:
            print("\nNo videos found!")
            return

        for idx, video in enumerate(videos, start=1):
            id, title, length, url, is_completed = video

            status = "✓ Completed" if is_completed else "○ Not completed"

            print(f"\n{idx}. {title}")
            print(f"   ID     : {id}")
            print(f"   Length : {length}")
            print(f"   URL    : {url}")
            print(f"   Status : {status}")
    except sqlite3.DatabaseError:
        print("\nOops something went worng...")

def add_video():
    title = input("\nVideo title: ")
    length = input("Video length: ")
    url = input("Video url: ")
    
    if not title or not length or not url:
        print("\nAll fields are required!")
        return
    
    try:
        cursor.execute("""
            INSERT INTO videos (title, length, url)
            VALUES (?, ?, ?)               
        """, (title, length, url))
        
        conn.commit()
    except sqlite3.DatabaseError:
        conn.rollback()
        print("\nOops something went worng...")

def update_video():
    list_all_videos()
    
    try:
        id = int(input("\nEnter video ID do you want to update: "))
    except ValueError:
        print("\nInvalid video ID!")
        return
    
    try:
        video = cursor.execute("""
            SELECT title, length, url FROM videos
            WHERE id = ?                      
        """, (id,)).fetchone()
        
        if not video:
            print(f"\nVideo not found with ID {id}!")
            return
        
        title, length, url = video
        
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
        
        cursor.execute("""
            UPDATE videos
            SET title = ?, length = ?, url = ?
            WHERE id = ?
        """, (new_title, new_length, new_url, id))
        
        conn.commit()
    except sqlite3.DatabaseError:
        conn.rollback()
        print("\nOops something went worng...")

def toggle_complite():
    list_all_videos()
    
    try:
        id = int(input("\nEnter video ID do you want to toggle: "))
    except ValueError:
        print("\nInvalid video ID!")
        return
    
    try:
        video = cursor.execute("""
            SELECT is_complited FROM videos
            WHERE id = ?                      
        """, (id,)).fetchone()
        
        if not video:
            print(f"\nVideo not found with ID {id}!")
            return
        
        is_complited = video[0]
        
        cursor.execute("""
            UPDATE videos
            SET is_complited = ?
            WHERE id = ?
        """, (not is_complited, id))
        
        conn.commit()
    except sqlite3.DatabaseError:
        conn.rollback()
        print("\nOops something went worng...")

def delete_video():
    list_all_videos()
    
    try:
        id = int(input("\nEnter video ID do you want to delete: "))
    except ValueError:
        print("\nInvalid video ID!")
        return
    
    try:
        video = cursor.execute("""
            SELECT is_complited FROM videos
            WHERE id = ?                      
        """, (id,)).fetchone()
        
        if not video:
            print(f"\nVideo not found with ID {id}!")
            return
        
        cursor.execute("""
            DELETE FROM videos where id == ?
        """, (id,))
        
        conn.commit()
    except sqlite3.DatabaseError:
        conn.rollback()
        print("\nOops something went worng...")

def main():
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
                list_all_videos()
            case "2":
                add_video()
            case "3":
                update_video()
            case "4":
                toggle_complite()
            case "5":
                delete_video()
            case "q":
                print("\nCatch you later!")
                break
            case _:
                print("\nOops invalid choice!")
                
    conn.close()

if __name__ == "__main__":
    main()
