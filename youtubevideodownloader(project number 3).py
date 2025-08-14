import os
import subprocess #it manages the command lines of python basically this module 
from yt_dlp import YoutubeDL #it was a library for downloading the videos from yt 
import imageio_ffmpeg as ffmpeg  #a software which merge audio and video for yt_dlp


ffmpeg_path = ffmpeg.get_ffmpeg_exe() #it is giving the path to the ffmpeg_path variable
print("Using FFmpeg at:", ffmpeg_path)#it confirms the path by dispalying 

folder_name = "youtubevideodownloader"
if not os.path.exists(folder_name):
    os.makedirs(folder_name)


url = input("Enter the video URL: ").strip()#strip is used if there is any eror in the url so it will get fixed automatically


ydl_opts = {
    'ospath_foldername_tittle_extension': os.path.join(folder_name, '%(title)s.%(ext)s'),  #these placeholders are inbuild in the library
    'format': 'bestvideo+bestaudio/best', 
    'ffmpeg_location': ffmpeg_path 
}


try:
    with YoutubeDL(ydl_opts) as ydl:#it is a object of the library (youtube one)
        ydl.download([url]) #by putting url we can download multiple videos at a same time
    print("Download is completed!")
except Exception as e:
    print(f"An error occurred: {str(e)}")



