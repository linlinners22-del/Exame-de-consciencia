import time

print("="*50)
print("Exame de Consciência - 10 Mandamentos")
print("="*50)

# Função para validar resposta
def obter_resposta(pergunta):
    while True:
        resposta = input(pergunta + " (sim/não): ")
        if resposta.lower() in ["sim", "não", "nao"]:
            return resposta.lower()
        else:
            print("Por favor, escreva 'sim' ou 'não'")

# 1º Mandamento
print("1º Mandamento - Amar a Deus sobre todas as coisas.")

perguntas = [
    "Deixei, culpa propria de conhecer as verdades da fé catolica?",
    "Alguma vez neguei ou duvidei da fé?",
    "Acreditei, segui ou professei algum ensinamento contrário à fé católica?",
    "Participei de alguma seita ou grupo que se opõe à fé católica?",
    "li algo, assisti ou ouvi algo contra deus",
    "Pratiquei ou colaborei com idolatria?",
    "invoquei a satanas? li livros ou assisti algo que falava sobre satanas ou coisas do tipo?",
    "Deixei de professar minha fé por medo ou vergonha?",
    "recebi o sacramentos sem respeito ou fé?",
    "Desesperei da salvação da minha alma?",
    "Pequei por presunção",
    "Acreditei na falsa doutrina que ensina que a salvação pode ser alcançada mesmo pecando ou sem a graça de Deus?",
    "Tive odio a deus ou a algum santo?",
    "Dei ouvido a conversas hereticas?",
    "Abracei ou segui heresias?",
    "Rejeitei a vontade de deus por medo ou por querer seguir meus próprios desejos?",
    "Deixei de rezar por muito tempo?",
    "falei mal de deus ou de algum santo?",
    "rezei sem devoção ou atenção?",
    "desrespeitei o jejum eucaristico?",
    "Tenho amado pessoas ou coisas mais do que a Deus?",
    "deixei de confessar um pecado por medo ou vergonha?",
    "desrespeitei pessoas e as tratei com desdem ou indiferença?",
    "Passei um dia sem rezar?",
    "Desperdicei o tempo em ociosidades ou coisas fúteis, deixando de dedicar tempo a Deus?",
    "Li, assinei ou compartilhei algo contra a fé católica?"]

sim=0
nao=0

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("="*50)
print("2º Mandamento - Não tomar o nome de Deus em vão.")
print("="*50)

perguntas = [
    "Pequei por blasfemia?",
    "irritei alguem com o proposito de fazer ela blasfemar?",
    "jurei com o nome de deus?",
    "fiz uma promessa a deus e não cumpri?",
    "zombei ou falei mal de deus ou de algum santo?",
    "tratei com negligencia as coisas de Deus?",
    "falei mal da igreja ou de pessoas que seguem a igreja?",
    "profanei o santissimo sacramento?",
    "Falei mal do papa ou de algum bispo?",
    "Acusei a igreja de ser corrupta ou de ter cometido erros?",
    "cantei musicas blasfemas?",
    "zombei da igreja?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("="*50)
print("3º Mandamento - Guardar domingos e festas de guarda.")
print("="*50)

perguntas = [
    "Faltou a missa dominical sem um motivo válido?",
    "cheguei atrasado ou sai mais cedo da missa por culpa propria?",
    "fiz propositalmente barulho ou distraí os outros durante a missa ou fiz com que faltassem?",
    "trabalhei ou fiz algo que me impedia de ir a missa em um domingo ou dia de festa?",
    "profanei a igreja por conversas ou atitudes desrespeitosas?",
    "fui a missa apenas para agradar alguem?",
    "Passei domingo na frente da televisão ou fazendo algo que me impedia de dedicar tempo a Deus?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1
print("="*50)
print("4º Mandamento - Honrar pai e mãe.")
print("="*50)
perguntas = [
    "zombei ou falei mal dos meus pais?",
    "desejei o pior para meus pais?",
    "deixei de rezar por meus pais?",
    "nao ajudei meus pais quando eles precisaram de mim?",
    "bati em meus pais?",
    "entristeci os com gestos, palavras ou atitudes?",
    "desrespeitei meus pais em assuntos moralmente importantes?",
    "roubei algo da casa de meus pais?",
    "ameacei o meu conjugue?",
    "deixei desarrumado minhas coisas irritando meus pais?",
    "deixei de levar meus estudos a serio?",
    "me aborreci e respondi mal a meus pais?",
    "deixei de amarmeus pais e irmãos? tenho sido um parasita dentro de casa?",
    "fiz meus pais/avós chorarem de desgosto ou tristeza?",
    "sou um filho que exige direitos e não cumpre deveres?",
    "fui desobediente menti para meus pais?",
    "menti para meus pais?",
    "obedeci meus superiores de má vontade?",
    "desrespeitei minha sogra ou sogro?",
    "tratei com injustiça ou autoritarismo meus subordinados?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("="*50)
print("5º Mandamento - Não matar.")
print("="*50)

perguntas = [
    "desejei o mal?",
    "agredi injustamente alguem?",
    "ofendi alguem?",
    "alimentei o desejo de vingança?",
    "matei ou mandei matar alguem?",
    "fiz aborto ou ajudei a fazer um aborto?",
    "apoiei conscientemente politicos que promovem o aborto?",
    "pratiquei eutanasia?",
    "fiz fertilização in vitro?",
    "tentei o suicidio ou ajudei a alguem a praticar o suicidio?",
    "usei por mero prazer drogas ou bebidas alcoolicas?",
    "cooperei com o pecado grave de alguem?",
    "deixei de ensinar o valor da vida?",
    "prejudiquei minha saúde ou a saúde de alguem por negligencia ou por prazer?",
    "amo mais animais que pessoas?",
    "defendo a vida e o ben estar de animais mais do que o bem estar de pessoas?",
    "feri alguem com palavras ou atitudes?",
    "sinto raiva de alguem e não a perdoo?",
    "sou invejoso ou ciumento?",
    "nao corrigi alguem que estava cometendo um erro ou um pecado grave?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("="*50)
print("6º Mandamento e 9º Mandamento - Não pecar contra a castidade e Não desejar a mulher do próximo.")
print("="*50)

perguntas = [
    "vivi uma uniao meramente civil ou um relacionamento sem a intenção de se casar?",
    "neguei relação a meu conjugue?",
    "defendi metodos contraceptivos?",
    "cometi adulterio?",
    "me masturbei?",
    "usei metodos artificiais que dispensam a relação sexual ou instrui que fizessem?",
    "me separei de meu conjugue?",
    "vi pornografia ou defendi?",
    "me divirto observando o corpo das pessoas?",
    "tenho me vestido de maneira sensual?",
    "aprovo a prostituição?",
    "zombei da virgindade de alguem?",
    "sou casado na igreja e após me separar cometi adulterio?",
    "fiz sexo sem ser casado?",
    "toquei em uma criança?",
    "usei de violencia a fim de levar uma pessoa a pecar contra a castidade?",
    "cometi pecados contra a natureza?",
    "defendi ou apoiei o sexo livre, a poligamia, etc?",
    "alimentei pensamentos que me levavam a pecar contra a castidade?",
    "tive conversas desonestas?",
    "tive familiaridade exagerada com alguem?",
    "deixei de ser cuidadoso ao escolher algo para assistir?",
    "faço do meu  esposo um objeto de prazer?",
    "usei de sexo só por prazer?",
    "me coloquei em perigo de pecado? coloquei meu conjugue?",
    "deixei de me preocupar se o ato é satisfatorio para ambos?",
    "frequentei lugares que me colocam em risco de cometer adulterio?",
    "olhei para os anuncios sexuais?",
    "escutei musicas de cunho sexual?",
    "tive conversas eroticas?",
    "toquei em uma criança?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("="*50)
print("7º e 9º Mandamento - Nao furtar ou cobiçar coisas alheias")
print("="*50)

perguntas = [
    "roubei algo?",
    "danifiquei os bens de alguem?",
    "obtive algo por meio de fraudes?",
    "perdi meus bens no jogo?",
    "desperdicei dinheiro com futilidade?",
    "me recusei a pagar uma divida?",
    "lesei o meu patrão?",
    "atrasei o salario de meus empregados?",
    "fui avarento?",
    "fiquei triste ou com raiva por outra pessoa ter algo que nao tinha?",
    "dei mais valor aos bens do que a salvação?",
    "me alegrei com o sofrimento do proximo?",
    "estou com algo que não é meu?",
    "gastei mal o dinheiro que me deram?",
    "deixei de agradecer a deus por meus bens?",
    "falsifiquei algo?",
    "agi com desonestidade?",
    "fui egoista?",
    "fui apegada a coisas materiais?",
    "Fui preguiçoso?",
    "deixei minhas coisas mal arrumadas?",
    "fiz dividas com o pensamento de nunca pagar?",
    "dei livre curso a pensamentos de como enganar alguem?",
    "dei prejuizo ao proximo?",
    "cometi algo ilegal em meu emprego?",
    "prejudiquei o estado?",
    "pratiquei pirataria?",
    "desperdicei comida?",
    "gastei dinheiro que não era meu?",
    "apostei em jogos de azar?",
    "quis roubar a gloria de deus?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("="*50)
print("8º Mandamento - Não levantar falso")
print("="*50)

perguntas = [
    "menti de forma grave sob um juramento ou tribunal?",
    "fingi doenças?",
    "dei ouvido a conversas sobre  a vida alheia?",
    "caluniei alguem?",
    "deixei de reparar calunias?",
    "fiz julgamentos temerarios?",
    "falei dos pecados de alguem?",
    "revelei segredos?",
    "provoquei intrigas?",
    "jurei falso ou assinei algo falso?",
    "digo que sou catolico mas não frequento a igreja?",
    "caluniei os sacerdotes?",
    "menti com a desculpa que  mentira nao matava ninguem?",
    "fui falso em minhas palavras?",
    "trai a confiança da minha familia?",
    "duvidei da honestidade de alguem?",
    "revelei defeitos de alguem?",
    "deixei de corrigir os males que causei?",
    "disseminei informações ruins?",
    "deixei de dizer a verdade?",
    "colaborei em minhas conversas, na calunia ou murmuração?",
    "semeei discordias?",
    "exagerei os defeitos do proximo?",
    "me deleitei em ouvir falar mal dos outros?",
    "humilhei alguem na frente dos outros?",
    "fiz alguem perder o emprego?",
    "fui hipocrita?",
    "fiz adulação ou bajulação?",
    "usei adulação para confirmar alguem num vicio grave?",
    "deixei de repreender quando deveria ter feito?",
    "usei as redes sociais para espalhar fake news?",
    "espalhei rumores ou boatos?",
    "mudei fatos?",
    "dei falso testemunho?",
    "ensinei falsidades?"]

for pergunta in perguntas:
    resposta = obter_resposta(pergunta)
    if resposta == "sim":
        sim += 1
    else:
        nao += 1

print("\n Resultado")
print("sim", sim)
print("não", nao)