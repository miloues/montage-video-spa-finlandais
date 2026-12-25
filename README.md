# montage-video-spa-finlandais

Montage vertical (1080x1920, 30 i/s, environ 35 s), sans voix off.

- `edl.txt` : liste des plans (numéro IMG, début, durée, vitesse, filtre)
- `cut.sh` : découpe des plans ; `ambiance.py` : son d'ambiance ; `guide.py` : texte minuté pour la voix off
- `render.sh` : rendu complet dans `build/`
- `transcrire.py` : repérage des paroles dans les rushes (faster-whisper)

Mettre les rushes `IMG_*` dans `rushes/` (non versionné), puis lancer `bash render.sh`.
Il faut ffmpeg, Python 3 et numpy.
