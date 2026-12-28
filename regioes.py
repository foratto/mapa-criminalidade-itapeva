"""Regiões de Itapeva usadas só no alerta de estupros, porque quase nenhum bairro tem casos bastantes para aparecer sozinho.
Cada bairro entrou pela posição dos outros registros dele (28/12/2026), com ou sem estupro. A lista é fixa de propósito:
se um bairro mudasse de região de um mês para o outro, a diferença entre os totais poderia revelar casos.
Bairro fora da lista conta como "sem região". Os primeiros nomes de cada linha são os citados na página."""
REGIOES={
'Centro e leste':'Centro|Vila São Benedito|Jardim Beija Flor|Vila Ofélia|Vila Santana|Vila Camargo II|Vila Ribas|Parque Longa Vida|Jardim Vitória|Central Park|Jardim Pôr do Sol',
'Norte':'Vila Nova|Vila Bom Jesus|Vila Aparecida|Jardim Virgínia|Conjunto Habitacional Tancredo Neves|Vila Isabel|Colina dos Pinheiros|Jardim Guanabara|Distrito Industrial|Jardim Belvedere|Jardim São Francisco|Jardim Nova Itapeva|Parque Vista Alegre|Parque Industrial|Conjunto Habitacional Emílio de La Rua Bajo',
'Extremo norte':"Vila Santa Maria|Jardim Bonfiglioli|Recanto Pilão D'água",
'Oeste':'Vila Dom Bosco|Jardim Maringá|Vila Mariana|Parque Cimentolândia|Jardim Europa|Vila Nossa Senhora de Fátima|Jardim Maringá III|Parque São Jorge|Jardim Califórnia|Horto do Ipê|Jardim Primavera|CECAP III|Vila Sônia|Jardim Dona Míriam|Conjunto Habitacional Paulo VI',
'Extremo oeste':'Jardim Bela Vista|Conjunto Habitacional São Camilo|Vila São Francisco|Vila Taquari|Residencial Morada do Sol|Portal Itapeva|Jardim Kantian|Vila dos Comerciários|Vila Boava|Vila Guarani|São Francisco|Cidade Jardim|Jardim São Paulo|Vista Alegre II|Loteamento Moradas de Itapeva|Conjunto Itapeva E|Jardim Europa III|Jardim Maringá IV|Vem Viver|Jardim Europa IV|Vista Alegre|Vila Taquari Guaçu',
'Sul e sudeste':'Jardim Grajaú|Bairro de Cima|Morada do Bosque|Jardim Ferrari|Jardim América|Jardim Brasil|Jardim Ferrari III|Jardim Santa Rosa|Vila São José|Vila São Miguel|Parque Planalto|Jardim Paulista|Mata do Carmo|Engenho Velho|Parque Paineiras|Vila Rica|Condomínio Mont Blanc',
'Zona rural e distritos':"Alto da Brancal|Guarizinho|Amarela Velha|Pacova|Bairro das Pedras|Caputera|Taquari|Faxinal|Pilão D'água|Taipinha|Leme|Lemes|Palmeirinha|Ribeirão Fundo|Cercadinho|Pintos|Agrovila|São Roque|Lagoa Grande|Engenheiro Bacelar|Areia Branca|Saltinho do Coqueiral|São Dimas|Antunes|Corujas|Takaoka|Mato Dentro|Prestes|Ribeirão Claro|Taquari-Guaçu|Espigão do Pacova|Invernada|Morro Cavado|Agrovila I|Agrovila IV|Betânia|Avencal|Jaó|Lavrinhas|Itanguá|Zona rural de Itapeva",
}
