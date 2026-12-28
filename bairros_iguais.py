"""Nomes que são o mesmo bairro, por cidade. Cada linha: nome que fica | nomes que entram nele. Conferido em 28/12/2026 por nome e localização.
"-" recebe o que não é nome de bairro. A comparação ignora acentos e maiúsculas.
Ficam separados de propósito os que têm número diferente (I, II...) e os que ficaram em dúvida: Leme e Lemes, Taquari e Vila Taquari,
Vista Alegre e Parque Vista Alegre, Vila Camargo sem número, São Francisco (Vila ou Jardim), Distrito e Parque Industrial."""
from area import CIDADES
IGUAIS={'Itapeva':'''
-|Bairro|Estrada|Travessa Sol Nascenete|Itabera|Area Rural de Ribeirao Grande|Não informado|Rod Jose Luiz Sguario|Próximo ao Pesqueiro do Kiko|Próximo Fait|Saída para Nova Campina|Referencia Antiga Estação de Trem
Zona rural de Itapeva|Rural|Area Rural|Area Rural de Itapeva|Zona Rural
Alto da Brancal|Alta da Branca|Alto Bancal|Alto Brancal|Alto da Branca|Bairro Alto D Brancal
Amarela Velha|Bairro Amarela Velha
Agrovila I|Agrovila Um|Bairro Agrovila I
Agrovila IV|Agrovila 4
Areia Branca|Distrito Areia Branca/bairro Sao Roque
Engenheiro Bacelar|Bacelar
Betânia|Bairro Bethania|Bethania
Caputera|Bairro Caputera
Cercadinho|Bairro Cercadinho
Engenho Velho|Bairro Engenho Velho
Espigão do Pacova|Bairro Espigao do Pacova|Proximo Espigao Pacova
Pacova|Bairro Pacova
Guarizinho|Bairro Guarizinho|Bº Guarizinho|Garizinho
Lagoa Grande|Bairro Lagoa Grande
Morro Cavado|Bairro Morro Cavado
Portão Preto|Bairro Portao Preto
São Dimas|Bairro Sao Dimas
São Roque|Sao Rooue
Taipinha|Bairro Taipinha|Km 10- Bairro Taipinha
Taquari|Bairro Taquari
Taquari-Guaçu|Taquari Guacu|Bairro Taquariguacu|Bairro Taquariguassu|Taquariguacu|Taquariguassu|Taquriguacu|Tauqariguassu
Vila Rica|Bairro Vila Rica
Conquista|Bairro da Conquista
Invernada|Bairro da Invernada
Várzea|Bairro Varzea|Bairro da Varzea|Bairro da Varge
Bairro das Pedras|das Pedras|das Pedras Rural
Bairro de Cima|Bº de Cima|Barro de Cima|Cima|de Cima|Sentido Bairro de Cima
Bairro de Cima I|Bairro de Cima 1|de Cima 1
Bairro de Cima II|Bairro de Cima 2
Cedro|Bairro do Cedro
Jaó|Bairro do Jao|Jao
Leme|Bairro do Leme|Estrada do Leme
Lemes|Bairro dos Lemes|dos Lemes
Pintos|Bairro dos Pintos|dos Pintos
Prestes|Bairro dos Prestes
Tomé|Bairro dos Tome|Bairros dos Tomes|Tome|dos Tome
Antunes|dos Antunes
Corujas|das Corujas
Jardim Beija Flor|Beija Flor|Jardim Beija-flor
Jardim Bela Vista|Bela Vista
Condomínio Residencial das Rosas|Bela Vista - Condominio das Rosas|Condominio Resdencial das Rosas|Residencial das Rosas
Vila Bom Jesus|Bom Jesus|Vila B Jesus
Jardim Bonfiglioli|Bonfiglioli|Jardim Bonfliguioli
Morada do Bosque|Bosque|Jardim Morada do Bosque|Morada O Bosque|Morada do Mosque
Vila Camargo I|Camargo 1|Vila Camargo 1
Conjunto Habitacional Paulina de Morais|Cdhu Paulina de Morais|Cdhu Paulinha de Moraes
Colina dos Pinheiros|Jardim Colina dos Pinheiros
Parque Cimentolândia|Cimentolandia
Cidade Jardim|Residencial Cidade Jardim
Vila Dom Bosco|Dom Bosco
Jardim Grajaú|Grajau
Jardim Guanabara|Guanabara
Jardim Guarani|Jarm Guarani
Horto do Ipê|Jardim Horto do Ipe
Conjunto Itapeva I|Itapeva I
Conjunto Itapeva II|Itapeva II
Conjunto Itapeva III|Itapeva 3
Conjunto Itapeva V|Itapeva V
Conjunto Itapeva E|Itapeva e
Conjunto Itapeva F|Itapeva F
Conjunto Habitacional Tancredo Neves|Tancredo Neves
Jardim América|Jardim America I
Jardim Doutor Pinheiro|Jardim Dr. Pinheiro
Vila Nossa Senhora de Fátima|Jardim Nossa Senhora de Fatima|Nossa Senhora de Fatima|Vila N S de Fatima|Vila Nossa Sra de Fatima
Conjunto Habitacional São Camilo|Vila Sao Camilo|Jardim Sao Camilo|Sao Camilo
Jardim Virgínia|Jardim Viriginiaa
Jardim Vitória|Conjunto Habitacional Jardim Vitoria
Jardim Kantian|Kantian|Katian|Loteamento Kantian
Parque Longa Vida|Longa Vida|Loteamento Longa Vida
Vila Mariana|Mariana|Vila Mariana - Raia|Vila Mariana, Itapeva
Jardim Maringá|Maringa|Vila Maringa
Vila Miguelzinho|Miguelzinho
Residencial Morada do Sol|Jardim Morada do Sol|Morada do Sol
Jardim Nova Itapeva|Nova Itapeva
Ouro Ville|Ouro Vile|Ouroville
Pilão D'água|Pilao D ´agua|Pilao D´agua|Pilao Dagua|Pilao de Agua
Recanto Pilão D'água|Recanto Pilao D'agua
Portal Itapeva|Portal|Loteamento Portal Itapeva
Vila Santa Maria|Bº Santa Maria|Sant Maria|Santa Maria|Stª Maria
Vila São Benedito|Sao Benedito|Via Sao Benedito
São Francisco|Bairro Sao Franscisco|Sao Frnacisco
Vila São Francisco|Vila Sao Fransciso|Vila Sao Francisco de Assis
Vila dos Comerciários|Vila Comerciarios
Vila Ofélia|Vila Ophelia
Vista Alegre II|Vista Alegre 2
CDHU|Cdhu
CECAP|Cecap
CECAP II|Cecap II
CECAP III|Cecap III
Vila Boava
Conjunto Habitacional Danilo Luciano Gimenez|Conjuntoi Habitacional Danilo Luciano Gimenez
Jardim Pôr do Sol
Jardim Dona Míriam
Vila Sônia
Lavrinhas
Itanguá
Mata do Carmo
Sudário
Tamanduá
Fazenda Moranguinho|Fazendo Moranguinho
Reserva Itapeva|Reverva Itapeva
Chapadão|Chapadao
Conjunto Habitacional Emílio de La Rua Bajo
''','Nova Campina':'''
-|Nova Campina II
Zona rural de Nova Campina|Area Rural de Nova Campina|Rural
Alegre|Bairro do Alegre
Barreiro|Bairro Barreiro|Bairro do Barreiro
Braganceiro|Bairro Braganceiro
Catetos|dos Catetos
Medeiros|dos Medeiros
Itaóca|Bairro Itaoca
Itaóca de Cima
Tijuca|Bairro Tijuca
CDHU|Cdhu
CDHU I|Cdhu 1
CDHU II|Cdhu 2
CDHU III|Cdhu 3
CDHU A|Cdhu A|Cdhu-a
Conjunto Habitacional José Calimério
Conjunto Habitacional João Calimério
Fazenda Nova Brasília I|Fazendsa Nova Brasilia I
Longa Vida|Parque Longa Vida
Longa Vida I|Vila Longa Vida 1
Longa Vida II|Vila Longa Vida II
Taquari-Guaçu|Taquariguacu
Trancho|Vila Trancho
Capoavinha|Bairro Capoavinha
Tamanduá
Água Quente
'''}
def mapa(sem):
    """{cidade: {nome sem acento em maiúsculas: nome que fica}}"""
    R={}
    for c in CIDADES:
        m=R[c]={}
        for l in IGUAIS[c].strip().split('\n'):
            p=l.split('|');f='' if p[0]=='-' else p[0]
            for x in (p[1:] if not f else p):
                k=sem(x).upper();assert m.get(k,f)==f,(c,x);m[k]=f
    return R
