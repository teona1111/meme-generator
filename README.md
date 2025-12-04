# Meme Generator

Mala Flask aplikacija za nalaganje slike, dodajanje zgornjega in spodnjega teksta ter generiranje memov.  
Projekt je popolnoma dockeriziran – aplikacija se zažene v Docker kontejnerju.

## Run v Dockerju

docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
