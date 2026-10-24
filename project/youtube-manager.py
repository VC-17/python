import json

def load_data():
    try:
        with open('youtube.txt','r') as file:
            return json.load(file) 
            # json.load() is a function in the json module that is used to parse a JSON-formatted string or 
            # file and convert it into a Python object (e.g., a dictionary or list). In this case, it reads 
            # the contents of the 'youtube.txt' file and converts it into a Python object.
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos,file)
        # json.dump writes the value in the file

def list_all_videos(videos):
    print("\n")
    print("*"*69)
    # enumerate() adds indexing to an iterable object 
    for index, video in enumerate(videos , start=1):
        print(f"{index}. {video['name']} , Duration : {video['time']}")
    print("\n")
    print("*"*69)

def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({'name':name , 'time':time})
    save_data_helper(videos)

def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to update"))
    if(1<=index<=len(videos)):
        name = input("Enter the new video name")
        time = input("Enter the new video time")
        videos[index-1] = {'name':name , 'time':time}
        save_data_helper(videos)
    else:
        print("Invalid index selected")

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to be deleted"))
    
    if 1<= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid video index selected")

def main():
    videos = load_data()
    while True:
        print("\n Youtube Manager | Choose an option:")
        print("1. List all videos")
        print("2. Add a new video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        # print(videos)
        match choice:
            case '1' : 
                list_all_videos(videos)
            case '2' :
                add_video(videos)
            case '3' :
                update_video(videos)
            case '4' :
                delete_video(videos)
            case '5' :
                break
            case _ :
                print("Invalid choice. Please try again.")

# the following line ensures that the main function is called when the script is executed directly
# the __name__ variable is a special built-in variable in Python that represents the name of the current 
# module. When a script is run directly, __name__ is set to "__main__". This allows us to control the 
# execution of code based on whether the script is being run directly or imported as a module in another 
# script.
if __name__ == "__main__":
    main()