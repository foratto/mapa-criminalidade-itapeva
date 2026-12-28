<div align="center">

# Mapa da criminalidade em Itapeva e Nova Campina

**Onde, quando e que tipo de crime foi registrado em Itapeva e Nova Campina (SP), desde janeiro de 2024.**

<a href="https://foratto.github.io/mapa-criminalidade-itapeva/"><img src="imagens/botao.png" alt="Abrir o mapa" width="280"></a>

Funciona no celular e no computador, sem cadastro.

<a href="https://foratto.github.io/mapa-criminalidade-itapeva/"><img src="imagens/mapa.png" alt="Tela inicial do portal: filtros, total de registros, mapa de calor de Itapeva e lista de tipos de crime" width="840"></a>

</div>

> **⚠️ Importante**
>
> Este é um projeto independente, sem vínculo com a SSP-SP, a Polícia Civil, as Prefeituras ou qualquer órgão oficial. Em caso de perigo, ligue **190**.

## O que dá para fazer

| Aba | O que mostra |
| --- | --- |
| **Mapa** | A concentração de registros nas duas cidades. De perto, a mancha de calor vira ruas coloridas. Dá para buscar um endereço, ver os registros perto de você, mostrar as delegacias e ligar a imagem de satélite. |
| **Horários** | Os dias e as horas com mais registros, e a evolução mês a mês. |
| **Lugares** | Os bairros, as ruas e os tipos de local com mais registros. Dá para comparar dois bairros e abrir a página de um bairro. |
| **Trajeto** | O que já foi registrado perto do seu caminho, no horário em que você passa, de carro ou a pé. |
| **Ajuda** | O que fazer depois de um crime, as delegacias mais próximas e o alerta de estupros, com totais por região de Itapeva, tipo de lugar e período do dia. |
| **Dados** | A comparação entre os anos, a fonte e os limites dos dados. |

Em Mapa, Horários, Lugares e Dados, você pode filtrar por cidade, bairro, período, tipo de crime, horário e dia da semana. O botão **Compartilhar** envia uma imagem do mapa e um link com os filtros escolhidos. Sua localização e seu trajeto não vão junto.

### Horários e dias com mais registros

<img src="imagens/horarios.png" alt="Quadro com os dias da semana e as horas do dia, do azul (poucos registros) ao vermelho (muitos)" width="840">

### Registros perto do seu trajeto

<img src="imagens/trajeto.png" alt="Trajeto da Vila Santa Maria ao Centro de Itapeva, colorido pela quantidade de registros em cada trecho" width="840">

### No celular

<img src="imagens/celular.png" alt="O portal aberto na tela de um celular" width="300">

<sub>Imagens de dezembro de 2026. Os números do site mudam quando os dados são atualizados.</sub>

## Como ler os números

- **Mais registros não significa, sozinho, mais risco.** O Centro recebe muito mais gente do que mora nele, e os totais não descontam isso.
- **É um histórico, não uma previsão.** Um número baixo não garante que um lugar ou um trajeto seja seguro.
- **Nem todo crime é denunciado.** O mapa só conhece o que virou boletim de ocorrência.
- **Um boletim pode contar mais de uma vez.** Cada registro é uma combinação de boletim e tipo de crime.
- **Mais da metade dos registros não está no mapa.** Nos dados até outubro de 2026, 55% não têm um ponto utilizável: a SSP-SP oculta o endereço de muitos casos, sobretudo de lesão corporal, e não localiza outros. Eles entram nos totais.
- **O ponto genérico ficou de fora.** Quando não localiza o endereço, a SSP-SP usa um ponto no meio da cidade. São 508 registros até outubro de 2026, retirados do mapa para não criar uma concentração falsa.
- **Falta a hora em parte dos registros.** Sem contar os estupros, 34% não informam.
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

Os nomes de bairros são digitados nos boletins e variam muito. Grafias diferentes foram unidas quando o nome ou a localização indicava que era o mesmo bairro.

## Para quem programa

O site é estático: HTML, JavaScript puro e arquivos de dados, sem servidor nem banco de dados. Os cálculos, inclusive os do trajeto, rodam no navegador. O endereço, a localização e o trajeto não são enviados a nenhum servidor.

Com o satélite ligado, as imagens vêm de fora: o GitHub, que hospeda o site, e a Esri recebem o endereço de internet (IP) do aparelho e sabem qual área foi aberta. Isso pode indicar a localização aproximada. Sem o satélite, a Esri não recebe nada.

Para abrir no seu computador:

```bash
git clone https://github.com/foratto/mapa-criminalidade-itapeva
cd mapa-criminalidade-itapeva
python3 -m http.server 8000 --directory docs
```

Depois, acesse `http://localhost:8000`.

<details>
<summary><b>Como os dados são atualizados</b></summary>

<br>

A SSP-SP publica as planilhas do estado inteiro, com cerca de 150 a 200 MB por ano. O `atualiza.py` verifica se há versão nova, separa os registros das duas cidades, refaz os arquivos e os compara com os que estão no ar. Se algo parece errado, como um mês com registros de menos ou um estupro com lugar ou horário, ele para, e a versão anterior continua valendo.

```bash
pip install python-calamine pandas pyarrow shapely scipy
npm install -g playwright && npx playwright install chromium

python3 atualiza.py baixa      # procura e baixa planilhas novas
python3 atualiza.py gera       # refaz os arquivos em uma cópia
python3 atualiza.py confere    # só siga se aparecer "TUDO CERTO"
python3 atualiza.py copia      # leva a cópia para a pasta do site
python3 atualiza.py registra   # anota quais planilhas já entraram
```

</details>

<details>
<summary><b>O que há em cada arquivo</b></summary>

<br>

| Arquivo | Função |
| --- | --- |
| `docs/` | O site publicado (`site` é um atalho para esta pasta) |
| `atualiza.py` | Conduz a atualização, do download à conferência |
| `area.py` | Cidades, coordenadas e enquadramento do mapa |
| `etl.py`, `bairros_iguais.py` | Leem as planilhas e unem as grafias dos bairros |
| `trechos.py`, `malha.py`, `enderecos.py` | Ligam registros e endereços às ruas |
| `comparacao.cjs`, `alerta.py`, `regioes.py` | Base de comparação dos trajetos e totais de estupros |
| `geo.py`, `base.py`, `delegacias.py` | Mapa de fundo e delegacias |
| `satelite.py` | Gera a imagem de satélite em `docs/sat/`. Não faz parte da atualização mensal. Precisa também de `pip install rasterio pillow` |
| `prova_site.cjs` | Abre o site no celular e no computador e testa as abas |

</details>

## Encontrou um erro?

[Escreva na página de relatos](https://github.com/foratto/mapa-criminalidade-itapeva/issues) e diga o que viu e em qual aba. Não publique dados pessoais nem detalhes que identifiquem vítimas.

---

Desenvolvido por **Foratto**.
