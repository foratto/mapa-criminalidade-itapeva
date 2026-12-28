"""O que muda de um lugar para outro: cidades, origem das coordenadas e enquadramento inicial do mapa.
As coordenadas dos arquivos são em 1e-4 (pontos) ou 1e-5 (traçados) grau a partir de X0, Y0. docs/rota.js repete X0, Y0 e LAT."""
import math
CIDADES=['Itapeva','Nova Campina']
X0,Y0,LAT=-49.25,-24.35,23.98
KX=math.cos(math.radians(LAT))
# lon mínima, lat mínima, lon máxima, lat máxima: as duas áreas urbanas, só Itapeva, só Nova Campina
QUADROS=[(-48.95,-24.15,-48.83,-23.93),(-48.935,-24.02,-48.84,-23.94),(-48.925,-24.14,-48.885,-24.105)]
# a SSP usa um ponto genérico no meio da cidade quando não localiza o endereço: não vale como localização
GENERICOS=[(-23.9841,-48.8812),(-24.1213,-48.9053)]
