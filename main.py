from pytube import YouTube

x = input("Video Link> ")

x = str(x)

YouTube(x).streams.first().download()
