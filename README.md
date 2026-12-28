# Mapa da criminalidade em Itapeva e Nova Campina

Veja onde, quando e quais crimes foram registrados em cada bairro e rua de Itapeva e Nova Campina (SP), com dados oficiais da Secretaria da Segurança Pública de São Paulo (SSP-SP).

**Endereço do site:** https://foratto.github.io/mapa-criminalidade-itapeva/

Desenvolvido por **Foratto**.

![Mapa de Itapeva e Nova Campina com a concentração de registros](imagens/mapa.png)

## O que dá para fazer

- **Mapa:** ver a concentração de registros e, de perto, as ruas coloridas pela quantidade. Dá para buscar um endereço, ver os registros perto de você e ligar a imagem de satélite.
- **Filtros:** cidade, bairro, ano, tipo de crime, horário e dia da semana.
- **Horários:** ver as horas e os dias com mais registros e a evolução mês a mês.
- **Lugares:** ver as listas de bairros e ruas, comparar dois bairros e abrir a página de um bairro.
- **Trajeto:** ver os registros perto de um caminho, de carro ou a pé.
- **Ajuda:** saber o que fazer depois de um crime e onde ficam as delegacias. Traz também os totais de estupros.
- **Dados:** comparar os anos e ver a fonte e os limites dos dados.
- **Compartilhar:** enviar uma imagem do mapa e um link com os filtros. Sua localização e seu trajeto não vão junto.

![Horas e dias com mais registros](imagens/horarios.png)

<img src="imagens/celular.png" alt="O portal aberto na tela de um celular" width="300">

<sub>Imagens de dezembro de 2026. Os números do site mudam quando os dados são atualizados.</sub>

## Como ler os números

- **Mais registros não significa, sozinho, mais risco.** O Centro recebe muito mais gente do que mora nele.
- **É um histórico, não uma previsão.** Um número baixo não garante que um lugar seja seguro.
- **Nem todo crime é denunciado.** O mapa só conhece o que virou boletim de ocorrência.
- **Mais da metade dos registros não está no mapa.** A SSP oculta o endereço de muitos casos, sobretudo de lesão corporal, e não localiza outros. Eles entram nos totais.
- **O ponto genérico ficou de fora.** Quando não localiza o endereço, a SSP usa um ponto no meio da cidade. São 508 registros até outubro de 2026, retirados do mapa para não criar uma concentração falsa.
- **Os meses recentes podem mudar** quando a SSP-SP revisa as planilhas.

## Proteção das vítimas

As duas cidades são pequenas, então o cuidado com cada registro é maior:

- Os registros de estupro têm **só o mês e o tipo**. Cidade, bairro, rua, local, dia e hora foram retirados de cada registro. A aba Ajuda traz só totais por região de Itapeva, tipo de lugar, período do dia, demora até o registro e cidade: arredondados de 5 em 5, sem número abaixo de 10 e até o último semestre completo.
- Quando a SSP oculta o endereço e o bairro tem menos de 10 registros, o bairro também foi retirado.

**Se você precisa de ajuda:** 190 (Polícia Militar), 180 (Central de Atendimento à Mulher) ou Disque 100 (violência contra crianças e adolescentes).

## De onde vêm os dados

| Dado | Fonte |
| --- | --- |
| Ocorrências | [SSP-SP](https://www.ssp.sp.gov.br/estatistica/consultas), planilhas SPDadosCriminais |
| Endereços | IBGE, Cadastro Nacional de Endereços para Fins Estatísticos |
| Delegacias | Polícia Civil de São Paulo e Assembleia Legislativa (Nova Campina, lista de 2018) |
| Ruas e mapa de fundo | Overture Maps Foundation e © colaboradores do [OpenStreetMap](https://www.openstreetmap.org/copyright) (ODbL) |
| Satélite, de longe | CBERS-4A, câmera WPM, agosto de 2025. INPE/CRESDA, no [acervo aberto da AWS](https://registry.opendata.aws/cbers/). Os arquivos de `docs/sat/` são derivados dela e seguem a licença [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.pt-br) |
| Satélite, de perto | [Esri World Imagery](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9), carregada direto do serviço da Esri. Não há cópia neste repositório. A chave de `docs/esri.json` fica visível porque o navegador precisa dela. Ela só dá acesso a mapas base e tem prazo de validade |

## Para quem programa

O site é estático: HTML, JavaScript puro e arquivos de dados, sem servidor. O endereço, a localização e o trajeto não são enviados a nenhum servidor.

Com o satélite ligado, as imagens vêm de fora: o GitHub, que hospeda o site, e a Esri recebem o endereço de internet (IP) do aparelho e sabem qual área foi aberta. Isso pode indicar a localização aproximada. Sem o satélite, a Esri não recebe nada.

```bash
python3 -m http.server 8000 --directory docs
```

Para atualizar os dados:

```bash
pip install python-calamine pandas pyarrow shapely scipy
npm install -g playwright && npx playwright install chromium

python3 atualiza.py baixa      # procura e baixa planilhas novas
python3 atualiza.py gera       # refaz os arquivos em uma cópia
python3 atualiza.py confere    # só siga se aparecer "TUDO CERTO"
python3 atualiza.py copia      # leva a cópia para docs/
python3 atualiza.py registra   # anota quais planilhas já entraram
```

| Arquivo | Função |
| --- | --- |
| `docs/` | O site (`site` é um atalho para esta pasta) |
| `area.py` | Cidades, coordenadas e enquadramento do mapa |
| `etl.py`, `bairros_iguais.py` | Leem as planilhas e unem as grafias dos bairros |
| `trechos.py`, `malha.py`, `enderecos.py` | Ligam registros e endereços às ruas |
| `comparacao.cjs`, `alerta.py`, `regioes.py` | Base de comparação dos trajetos e totais de estupros |
| `geo.py`, `base.py`, `delegacias.py` | Mapa de fundo e delegacias |
| `satelite.py` | Gera a imagem de satélite em `docs/sat/`. Não faz parte da atualização mensal. Precisa também de `pip install rasterio pillow` |
| `prova_site.cjs` | Abre o site no celular e no computador e testa as abas |

## Encontrou um erro?

[Escreva na página de relatos](https://github.com/foratto/mapa-criminalidade-itapeva/issues). Não publique dados pessoais nem detalhes que identifiquem vítimas.
