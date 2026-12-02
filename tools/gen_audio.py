import json, subprocess, base64, sys, os
d=json.load(open(sys.argv[1])); out=sys.argv[2]
import pathlib; M=str(pathlib.Path(__file__).with_name("voice"))+"/en_US-hfc_female-medium.onnx"; os.makedirs("clips",exist_ok=True)
def tts(text,name):
    wav=f"clips/{name}.wav"; mp3=f"clips/{name}.mp3"
    subprocess.run(["piper","-m",M,"-f",wav,"--length-scale","1.08","--sentence-silence","0.45"],input=text.encode(),check=True,capture_output=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",wav,"-ac","1","-ar","22050","-b:a","40k",mp3],check=True)
    return "data:audio/mpeg;base64,"+base64.b64encode(open(mp3,"rb").read()).decode()
A={"_intro":tts(d["intro"]["text"].replace("defence","defense"),"intro")}
i=0
for g in d["groups"]:
    for it in g["items"]:
        A[it["t"]]=tts(f'{it["t"]}. {it["m"]}',f"c{i}"); i+=1
A["_perfect"]=tts("Perfect score! Great job!","perf")
json.dump(A,open(out,"w")); print(len(A))
