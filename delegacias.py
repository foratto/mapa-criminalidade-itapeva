"""site/delegacias.json: endereços e fontes conferidos em 28/12/2026; pontos do cadastro de endereços do IBGE, no sistema do mapa.
2º, 3º e 4º DP de Itapeva ficam fora: as listas encontradas dão endereços diferentes e nenhuma é oficial e atual."""
import json
from area import KX,X0,Y0
PDF='https://www.policiacivil.sp.gov.br/portal/ShowProperty?nodeId=%2FdipolContent%2FUCM_071416%2F%2FidcPrimaryFile&revision=latestreleased&dID=dID%3A+98544'
L=[('1','1º Distrito Policial e Plantão Permanente de Itapeva','Rua Capão Bonito, 375','','Itapeva','(15) 3521-5562',-23.97308,-48.87765,1,'Polícia Civil',PDF),
('M','Delegacia de Defesa da Mulher de Itapeva','Rua Everaldo Nilton Chiavini, 173','Central Park','Itapeva','(15) 3522-1042',-23.98798,-48.88522,0,'Polícia Civil',PDF),
('N','Delegacia de Polícia de Nova Campina','Rua João Antônio Marins, 52','Centro','Nova Campina','(15) 3535-1120',-24.12389,-48.90748,0,'Assembleia Legislativa, lista de 2018','https://www.al.sp.gov.br/spl/2018/03/Acessorio/1000207615_1000162548_Acessorio.pdf')]
json.dump([dict(s=s,nome=n,end=e,bairro=b,cidade=c,tel=t,x=round((lo-X0)*1e4*KX,1),y=round((la-Y0)*1e4,1),aprox=a,fonte=f,url=u) for s,n,e,b,c,t,la,lo,a,f,u in L],open('site/delegacias.json','w'),ensure_ascii=False,separators=(',',':'))
