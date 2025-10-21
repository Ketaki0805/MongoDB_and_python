from pymongo import MongoClient


client=MongoClient("mongodb+srv://project:<password>@ketaki0805.aqio02e.mongodb.net/",tlsAllowInvalidCertificates=True)

db=client["ketaki0805"]
collection=db["users"]
print(collection)

def add_video(name,time):
    collection.insert_one({"name":name,"time":time})
def list_videos():
    for video in collection.find():
        print(f"ID:{video['_id']} , Name: {video['name']},Time: {video['time']}")

def update_video(video_id,name,time):
    collection.update_one(
        {"_id":video_id},
        {"$set":{"time":time,"name":name}}
    )

def delete_video(video_id):
    collection.delete_one({"_id":video_id})

def main():
    while True:
        print("\n Youtube app")
        print("\n List all Youtube video")
        print("\n Add a Youtube video")
        print("\n Update a Youtube video")
        print("\n Delete a Youtube video")
        print("\n Exit")
        choice=input("Enter your choice")

        if choice=="1":
            list_videos()
        elif choice=="2":
         name=input("Enter video name: ")
         time=input("Enter time: ")
         add_video(name,time)
        elif choice=="3":

         video_id=input("Enter video id: ")
         name=input("Enter updated video name: ")
         time=input("Enter updated time: ")
         update_video(video_id,name,time)
        elif choice=="4":
          delete_video(video_id)
        elif choice=="5":
            break
        else:
            print("Invalid choice")


if __name__ == '__main__':
    main()