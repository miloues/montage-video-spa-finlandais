C=[(.2,1.4,"Vous avez remarqué ?"),(1.5,2.95,"On passe notre vie à dire :"),(3,4.25,"vivement le week-end,"),(4.3,5.65,"vivement les vacances…"),(5.7,8.35,"et finalement, on passe tellement\\Nde temps à courir"),(8.4,11.4,"qu’on oublie parfois de profiter\\Ndu moment présent."),(11.6,14.3,"Aujourd’hui, on a décidé\\Nde changer un peu de routine"),(14.4,17.2,"et de découvrir\\Nle spa finlandais."),(17.4,34.8,"(voix off terminée)")]
h="""[Script Info]
PlayResX: 720
PlayResY: 1280
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Inter,40,&H00FFFFFF,&H00000000,&H00000000,1,1,3,0,2,40,40,300
[Events]
Format: Layer,Start,End,Style,Text
"""
t=lambda s:f"0:00:{s:05.2f}"
open("build/guide.ass","w").write(h+"".join(f"Dialogue: 0,{t(a)},{t(b)},D,{x}\n" for a,b,x in C))
