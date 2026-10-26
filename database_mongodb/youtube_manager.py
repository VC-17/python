from pymongo import MongoClient
from bson import ObjectId 
# objectId is passed as string from the terminal but we need to convert it to bson type ObkectId
# bcz mongodb stores id as objectid

client = MongoClient("mongodb+srv://<dbUsername>:<password>@cluster0.yj6nul1.mongodb.net/",
                     tlsAllowInvalidCertificates=True)
# to use the code , just paste the link to the database above
db = client["yt"]
# name of the database is yt now 

video_collection = db["videos"]
# created a collection videos in the database

print(video_collection)


def list_videos():
    # find_one returns an iteratable object
    for video in video_collection.find():
        print(f"ID : {video["_id"]} , Name : {video["name"]} , Time : {video["time"]}")

def add_video(name , time):
    video_collection.insert_one({"name":name , "time":time})

def update_video(video_id , new_name , new_time):
    video_collection.update_one(
        {"_id":ObjectId(video_id)},
        {"$set": {"name" : new_name , "time":new_time}}
    )

def delete_video(video_id):
    video_collection.delete_one({"_id":ObjectId(video_id) })

def main():
    while True :
        print("\n Youtube Manager | Choose an option:")
        print("1. List all videos")
        print("2. Add a new video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if(choice=='1'):
            list_videos()
        elif(choice=='2'):
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            add_video(name,time)
        elif(choice=='3'):
            video_id = input("Enter the video id to update: ")
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            update_video(video_id,name,time)
        elif(choice=='4'):
            video_id = input("Enter the video id to delete: ")
            delete_video(video_id)
        elif(choice=='5'):
            break
        else :
            print("Enter a valid option")

if __name__ == "__main__" :
    main()