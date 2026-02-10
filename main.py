from pytubefix import YouTube

x = input("Video Link> ")
y = input("More settings(y/n)> ")

x = str(x)

yt = YouTube(x)

if y == "y":
  #progressive
  set1 = input("progressive(y/n)> ")
  if set1 == "y":
    set1 = True
  elif set1 == "n":
    set1 = False
    yt.streams.get_audio_only().download(mp3=True)
  else:
    print("not a valid response")


  #File type
  set2 = input("file type(mp4/mp3)> ")
  if set2 == "mp4":
    set2 = "mp4"
    yt.streams.filter(progressive=set1, file_extension='mp4').order_by('resolution').desc().first().download()
  elif set2 == "mp3":
    set2 = "mp3"
    yt.streams.get_audio_only().download(mp3=True)
  else:
    print("not a valid response")

  #download video



elif y == "n":
  try:
  yt.streams.filter(progressive=True, file_extension="mp4").order_by("resolution").desc().first().download()
except:
  print("could not download video")
else:
  print("not a valid response")

