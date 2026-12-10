# Manipulació de *strings* amb Python
## *Strings*
Els *strings* son cadenes de caràcters.

El tipus de dada és `str` a Python.
```py
text = "Barcelona"

print(type(text))

# string
```

Cada caràcter ocupa una posició dins la cadena, que s’assigna mitjançant un índex. Els índex comencen al 0, i l’últim és el -1.

## Indexació i selecció
L’accés a una seqüència de caràcters determinada - el que es coneix com a *slicing* - es fa de manera directa amb la notació de corxets.

- Especificant un únic índex s’accedeix a un únic caràcter ([i]).  
- Especificant dos índex separats amb : s’accedeix als caràcters que ocupen el primer índex (0) i l’últim índex sense estat inclòs ([inici:final-1]).  
- Especificant un únic índex i : s’accedeix als caràcters que ocupen el primer índex i fins l’últim inclòs ([inici:]). Si es fa a la inversa, s’accedeix als caràcters des del primer fins a l’índex especificat -1 ([:final-1]). Funciona igual amb índexs negatius.  
- Amb dos signes :: s’especifica que es vol fer un salt en la selecció de caràcters.  AMPLIAR!!
```py
text = "Barcelona"

print(text[0]) # Primer caràcter
# B

print(text[2:4]) # Caràcters que ocupen les posicions de la 3 a la 5 - sense incloure el cinquè
# rc

print(text[5:]) # Caràcters des del quart a l'últim
# lona
print(text[:5]) # Caràcters des del primer al quart
# Barce
print(text[-2:]) # Caràcters des del penúltim al primer
# nolecraB

print(text[::2]) # Tots els caràcters cada dos
# Breoa
```

PARLAR DE LOC I ILOC (això és pandas…)

## Mètodes de manipulació
Python té incorporats molts i diferents mètodes per treballar amb cadenes de text. D’entre tots els seus mètodes es poden destacar:

- str.`capitalize()`

Retorna una còpia de l’string amb la primera lletra majúscula i la resta en minúscules.
```py
'BARCELONA'.capitalize()

# 'Barcelona'
```

- str.`count()`

Retorna el nombre de vegades que es repeteix un patró.

Si no s’especifica una posició d’inici, s’interpreta que es vol comptar des de la posició 0; si no s’especifica una posició final, s’interpreta que es vol comptar fins l’últim índex.

Si no s’especifica un string de cerca (‘’), retorna la llargada de la cadena +1.
```py
'bcn, bcn, bcn'.count('bcn')
# 3

'bcn, bcn, bcn'.count('bcn', 5)
# 2

'bcn, bcn, bcn'.count('bcn', 4, 8)
# 1

'bcn, bcn, bcn'.count('')
# 14
```

- str.`endswith()`

Retorna *True* si l’*string* acaba amb el sufix especificat, i si no retorna *False*.

Es pot fer passar una tupla - i no una llista - de sufixos sobre els que cercar. Si un dels dos coincideix, el resultat serà *True*.

Es pot afegir una posició inicial i final sobre la que limitar la cerca.
```py
'Barcelona mola'.endswith('la')
# True

'Barcelona mola'.endswith(('la', 'ona'))
# True
'Barcelona mola'.endswith(['la', 'ona', 'a'])
# TypeError: endswith first arg must be str or a tuple of str, not list 

'Barcelona mola'.endswith('na', 0, 9)
# True
```

- str.`startswith()`

Retorna *True* si l’*string* comença amb el prefix especificat, i si no retorna *False*.

Funciona de manera anàloga a `endswith`, podent especificar una tupla de prefixos i una posició inicial i final de cerca.
```py
'Barcelona mola'.startswith('Ba')
# True

'Barcelona mola'.startswith(('Ba', 'C'))
# True

'Barcelona mola'.startswith('mo', 10, 13)
# True
```

- str.`find()`

Retorna l’índex més baix que coincideix amb l’element de cerca. Retorna -1 quan no troba l’element especificat.

Es pot especificar un inici i final de cerca dins de la cadena de text.
```py
'Barcelona'.find('cel')
# 3

'Barcelona Barcelona'.find('cel', 10)
# 13

'Barcelona'.find('mar')
# -1
```

- str.`rfind()`

Funciona igual que `find`, però retorna l’índex més alt.
```py
'Barcelona Barcelona'.rfind('cel')
# 13
```

- str.`format()`

A l'*string* sobre el qual s’aplica el mètode es permet insertar elements especificats com a arguments. La posició dels elements a insertar ha d’estar especificada en parèntesis corbats {}.

Cada camp de substitució ha de ser referenciat posicionalment com a arguments del mètode, de manera automàtica o explícitament amb els índex posicionals.
```py
"La suma de {} i {} és {}".format(2, 3, 2+3) # Substitució posicional
# 'La suma de 2 i 3 és 5'

"La suma de {2} i {0} és {1}".format(3, 2+3, 2) # Substitució per índex explícits
# 'La suma de 2 i 3 és 5'
```

També poden utilitzar-se variables i referir-se a elles.
```py
"La suma de {a} i {b} és {resposta}".format(a=2, b=3,resposta=2+3)
# 'La suma de 2 i 3 és 5'
```

En aquest mètode, tot el que no està contingut entre parèntesis corbats és considerat text literal, i és copiat exactament igual en el text de sortida.

De cada argument d’ompliment que acaba dins dels { } pot especificar-se un format de sortida utilitzant la notació : dins dels parèntesis (el que es coneix com a especificacions de format, *format specifications*).

D’entre aquestes especificacions s’inclouen:

- Ompliment (*fill*): qualsevol caràcter.  
- Alineació (*align*): “<” esquerra; “>” dreta; “^” centrat.  
- Agrupació (*grouping*): “,” o “_” per separar els milers.  
- Precisió amb agrupació (*precision_with_grouping*): “.” per indicar el nombre de xifres significatives.  
- Tipus (*type*): ‘b’ binari; ‘d’ decimal; ‘x’ hexagesimal; ‘n’ decimal com “d” però aplicant la configuració local per inserir el separador apropiat.  
- Tipus de presentació (*presentation types*) per números: ‘e’ notació científica; ‘f’ notació decimal fixa; ‘%’ percentatge.
```py
"La suma de {a:,} i {b:,} és {resposta:,}".format(a=2000, b=3000, resposta=2000+3000) # separador de milers
# 'La suma de 2,000 i 3,000 és 5,000'

"La suma de {a:.2} i {b:.2} és {resposta:.3}".format(a=2.442, b=3.781, resposta=2.442+3.781) # xifres significatives
# 'La suma de 2.4 i 3.8 és 6.22

"La suma de {a:.2f} i {b:.2f} és {resposta:.2f}".format(a=2.442, b=3.781, resposta=2.442+3.781) # número de decimals
# 'La suma de 2.44 i 3.78 és 6.22'

"La suma de {a:b} i {b:b} és {resposta:b}".format(a=2, b=3, resposta=2+3) # format binari
# 'La suma de 10 i 11 és 101'

correctes = 12
total = 15
"S'ha obtingut el {:.2%}% de respostes correctes".format(correctes/total) # format percentatge especificant el nombre de xifres decimals
# 'S'ha obtingut el 80.00%% de respostes correctes'
```

- str.`isdecimal()`

Retorna *True* si tots els caràcters de l’*string* son números decimals, i almenys hi ha un caràcter.

- str.`isdigit()`

Retorna *True* si tots els caràcters de l’*string* son dígits, i almenys hi ha un caràcter. Aquest mètode accepta dígits especials com els superíndexs.

- str.`isnumeric()`.

Retorna True si tots els caràcters de l’string son caràcters numèrics, i almenys hi ha un caràcter. Inclou els valors decimal i digit, i és el mètode que accepta més dígits especials (qualsevol caràcter amb significat numèric).
```py
'0123'.isnumeric()
# True

'-12'.isnumeric()
# False

'12.5'.isnumeric()
# False

'abc'.isnumeric()
# False
```

- str.`islower()`

Retorna *True* si tots els caràcters de l’*string* son en minúscula, i almenys hi ha un caràcter.

- str.`isupper()`

Retorna *True* si tots els caràcters de l’*string* son en majúscula, i almenys hi ha un caràcter.
```py
'pau'.islower()
# True

'paU'.islower()
# False

'PAU'.isupper()
# True

'PAu'.isupper()
# False
```

- str.`lower()`

Retorna una còpia de l’*string* amb tots els caràcters convertits a minúscula.

- str.`upper()`

Retorna una còpia de l’*string* amb tots els caràcters convertits a majúscula.

- str.`swapcase()`

Retorna una còpia de l’*string* amb els caràcters majúscula i minúscula invertits.

- str.`title()`

Retorna una còpia de l’*string* amb format títol, és a dir, amb totes les paraules començant en majúscula i la resta en minúscula.
```py
'PAU REBULL'.lower()
# pau rebull

'pau rebull'.upper()
# PAU REBULL

'Pau Rebull'.swapcase()
# pAU rEBULL

'paU rebuLL'.title()
# Pau Rebull
```

- str.`replace()`

Retorna una còpia de l’*string* amb els canvis que s’especifiquin.

El paràmetre *old* especifica els caràcters que es desitgen substituir, i el paràmetre *new* els caràcters substituts.

El paràmetre count especifica el nombre d’elements coincidents que es volen substituir, en ordre. Si no s’especifica, es substituiran tots.
```py
'bcn bcn bcn'.replace('bcn', 'gir')
# gir gir gir

'bcn bcn bcn'.replace('bcn', 'gir', 2)
# gir gir bcn
```

- str.`split()`

Retorna una llista de les paraules presents a l’string que es troben delimitades per un separador específic.

El separador queda especificat amb el paràmetre *sep*, i és l’espai en blanc per defecte. El separador pot ser qualsevol caràcter o conjunt de caràcters.

Es pot especificar un número màxim de separacions amb el paràmetre *maxsplit*.
```py
'Pau Rebull Robert'.split()
# ['Pau', 'Rebull', 'Robert']

'Pau--Rebull--Robert'.split('--')
# ['Pau', 'Rebull', 'Robert']

'Pau--Rebull--Robert'.split('--', maxsplit=1)
# ['Pau', 'Rebull--Robert']
```

- str.`join()`

Retorna un *string* consistent en la concatenació dels strings presents en un objecte iterable (com una llista, o un propi *string*).

El separador entre elements és l’objecte sobre el qual s’aplica el mètode.
```py
'.'.join(['Bar','cel','ona'])
# Bar.cel.ona

' '.join('Python')
# P y t h o n
```

- str.`strip()`

Retorna una còpia de l’*string* amb els espais en blanc inicials i finals eliminats.

El paràmetre *chars* indica quin tipus de caràcter eliminar, que per defecte és l’espai en blanc. Es poden indicar tots els caràcters que es vulgui i son totes les possibles combinacions d’aquests els que seran eliminats, no els caràcters individuals tal i com estan escrits.

Els caràcters especificats es van eliminant dels extrems de l’*string* fins que s’assoleix un caràcter que no coincideix amb el conjunt de caràcters de *chars*.
```py
' Barcelona '.strip()
# Barcelona

'Barcelona'.strip('Bar')
# celon
```

## Expressions regulars
Una expressió regular (*regular expression* o *RE*, *regex*) especifica un conjunt de *strings* que coincideixen.

El mòdul per excel·lència a Python és `re`.

La seva sintaxi compta amb un seguit de caràcters especials per construir les expressions regulars: ‘. ^ $ * + ? { } [ ] \ | ( )’.

### Coincidències de caràcters
**.** (punt). Permet fer coincidir qualsevol caràcter, tret d’una nova línia.
```py
re.findall('r.', 'pau rebull robert') # El caràcter 'r' i qualsevol caràcter posterior
# ['re', 'ro', 'rt']
```

**[ ]**. Permet especificar un conjunt de caràcters concrets per cercar.

Els caràcters es buscaran individualment. Si es separen amb un guió es buscarà el rang de caràcters: [a-z] cerca qualsevol lletra i [0-9] cerca qualsevol número entre 0 i 9. Si s’escapa el guió (\-) es buscarà el caràcter guió com a caràcter.
```py
re.findall('[az]', 'pau rebull robert') # Només es busca 'a' i 'z'
# ['a']

re.findall('[a-z]', 'pau rebull robert') # Es busca totes les lletres de la 'a' a la 'z'
# ['p', 'a', 'u', 'r', 'e', 'b', 'u', 'l', 'l', 'r', 'o', 'b', 'e', 'r', 't']

re.findall('[0-9]', '01259') # Es busquen tots els números
# ['0', '1', '2', '5', '9']
```

Amb el [] es permet cercar els caràcters especials '(', '+', '*', '$' i ')' de manera literal. També els caràcters literals '[', ']' i '|'.
```py
re.findall('[0-9$]', '0$125$9') # Es busquen tots els números i el caràcter '$'
# ['0', '$', '1', '2', '5', '$', '9']
```

El caràcter **^**, situat davant del conjunt, permet excloure els caràcters indicats i cercar sobre tot l’*string*.
```py
re.findall('[^p]', 'pau rebull robert') # Tots menys la 'p'
# ['a', 'u', ' ', 'r', 'e', 'b', 'u', 'l', 'l', ' ', 'r', 'o', 'b', 'e', 'r', 't']
```

**\\**. És el caràcter que, en expressions regulars, permet cercar caràcters reservats com a literals.
```py
re.findall('[ab\-c]', 'hola-carabola-!') # Es busquen les lletres a, b, c i el guió 
# <>:1: SyntaxWarning: invalid escape sequence '\-'
# <>:1: SyntaxWarning: invalid escape sequence '\-'
# /tmp/ipykernel_982/300686329.py:1: SyntaxWarning: invalid escape sequence '\-'
  # re.findall('[ab\-c]', 'hola-carabola-!')
# ['a', '-', 'c', 'a', 'a', 'b', 'a', '-']

```

La manera de treballar utilitzant el *backslash* és amb *raw strings*, afegint una **r** davant l’expressió. D’aquesta manera, Python reconeix que es vol escapar el caràcter.

En el cas del guió, no és necessari escapar-lo si es situa al principi o al final del conjunt.
```py
re.findall(r'[ab\-c]', 'hola-carabola-!')
re.findall('[abc-]', 'hola-carabola-!')

# ['a', '-', 'c', 'a', 'a', 'b', 'a', '-']
```

Existeixen seqüències precedides per '\' que representen conjunts de caràcters predefinits i que permeten simplificar les expressions regulars. Les més habituals i senzilles son:

- \A

Coincidència només al principi de l’*string*.

- \d

Coincidència de qualsevol número decimal; És equivalent a [0-9].

- \D

Coincidència de tot menys qualsevol número decimal; És equivalent a [^0-9].

- \s

Coincidència de qualsevol caràcter d’espai en blanc; És equivalent a [ \t\n\r\f\v].

- \S

Coincidència de tot menys qualsevol caràcter d’espai en blanc; És equivalent a [^ \t\n\r\f\v].

- \w

Coincidència de qualsevol caràcter alfanumèric; És equivalent a [a-zA-Z0-9_].

- \W

Coincidència de tot menys qualsevol caràcter alfanumèric; És equivalent a [^a-zA-Z0-9_].

- \z

Coincidència només al final de l’*string*.

Aquestes seqüències poden ser incloses dins del conjunt de caràcters de cerca de manera directa.
```py
re.findall(r'[\s$&]', 'p&u re$ull ro$ert') # Només espais en blanc (\s), i els símbols '$' i '&'
# ['&', ' ', '$', ' ', '$']
```

### Repeticions de caràcters
**\***. Causa que l’expressió regular cerqui la coincidència dels caràcters previs 0 o més vegades.

Aquest tipus d’operador es coneix com de tipus *greedy*, que intenta obtenir el màxim de coincidències possibles quan avalua la cadena.
```py
re.findall('a[bcd]*', 'abcbd')
# ['abcbd']
```

En l’exemple anterior, després del caràcter ‘a’ es busca entre 0 i totes les coincidències possibles dels caràcters ‘bcd’. Les coincidències son moltes: ‘b’, ‘c’, ‘d’, ‘bc’, ‘cd’..., però com que l'operador * està configurat per obtenir la major de les coincidències, acaba retornant ‘bcbd’.

Quan hi ha una part posterior de la cerca que ja no compleix el patró demanat, el motor de coincidència fa un pas enrere (*backtracking*) i torna a cercar coincidències amb menys caràcters. Per exemple:
```py
re.findall('a[bcd]*b', 'abcbd')
# ['abcb']
```

Amb l’expressió anterior ‘a[bcd]*b’, es cerca una coincidència d’una lletra ‘a’, seguit de zero o més lletres ‘bcd’, seguit i acabat amb la lletra ‘b’. Contra l’string ‘abcbd’ el motor de cerca opera com segueix:
 
- Primera lletra ‘a’ encaixa.  
- El conjunt [bcd]*, arribant fins al màxim, troba la coincidència ‘bcbd’.  
- El motor de cerca prova de cercar l’últim caràcter ‘b’ del patró, però ha estat agafat en el pas anterior i no es troba disponible; en conseqüència falla.  
- El motor tira enrere fins després de la ‘a’ i tornar a cercar el conjunt [bcd]* però amb un caràcter menys. El resultat és la coincidència ‘bcb’.  
- Ara es torna a cerca l’última ‘b’ a la cadena, però el que queda és la ‘d’ final i torna a fallar.  
- El motor torna enrere de nou fins després de la ‘a’ i torna a cercar el conjunt [bcd]* de nou amb un caràcter menys. El resultat és ‘bc’.  
- El motor cerca la ‘b’ fnal del patró i ara sí troba coincidència.  
- La cerca s’acaba perquè ja no hi ha més parts del patró a cercar, donant **abcb** com a resultat. La ‘d’ final de la cadena no s’ha acabat analitzant.

Aquest exemple demostra com el motor de coincidències arriba tant lluny com pot de primeres, i si no hi ha cap coincidència torna enrere i aplica progressivament un caràcter menys fins a zero coincidències.

**+**. Causa que l’expressió regular cerqui la coincidència 1 o més vegades.

Funciona igual que *, però assegura que almenys hi hagi una coincidència entre cadenes.
```py
re.findall(r'a[bcd]*b', 'ab')
# ['ab']

re.findall(r'a[bcd]+b', 'ab')
# []
```

En aquest segon exemple, utilitzant * s’accepta que no hi hagi cap coincidència [bcd] entre la ‘a’ i la ‘b’ finals, i aquests caràcters son els retornats. En canvi, amb + s’ha de complir que almenys existeixi una coincidència; com que no en pot proporcionar cap, retorna una llista buida.

**?**. Causa que l’expressió regular cerqui la coincidència 0 o 1 vegades.

Seguint amb l’exemple anterior, un patró ‘a[bcd]?b’ pot cercar les coincidències següents: ‘ab’, ‘abb’, ‘acb’ o ‘adb’; amb 0 coincidències o 1 coincidència per cada lletra del conjunt, però no podrà retornar mai ‘abcb’ perquè serien dues coincidències.

Es pot entendre com que fa que un caràcter sigui opcional.

**{m}**. Especifica que exactament *m* còpies de l’expressió regular precedent han de coincidir.

**{m,n}**. Especifica que entre *m* i *n* còpies de l’expressió regular precedent han de coincidir. Quan s’omet *m* s’interpreta que el límit inferior és 0, mentre que quan s’omet *n* s’interpreta que no hi ha límit superior.
```py
re.findall('a/{2}b', 'a//b')
# ['a//b']

re.findall('a/{1,3}b', 'a///b')
# ['a///b']

re.findall('a/{,3}b', 'a///b')
re.findall('a/{1,}b', 'a///b')
# ['a///b']
```

Aquest tipus d’expressió és una notació equivalent a la dels operadors anteriors. Així, el '*' és equivalent a {0,}, el '+' és equivalent a {1,}, i el '?' és equivalent a {0,1}.

------

**^** (caret). Permet fer coincidir l’inici de l’*string*.

**$**. Permet fer coincidir el final de l’*string*.

**|**. Permet cercar entre grups d’expressions regulars. A l’actuar com l’operador OR, un cop s’ha obtingut una coincidència es deixa de cercar.

-------

### Mètodes de RE
Un cop es té un objecte representant una expressió regular, es poden aplicar diferents mètodes.

Els més significatius son els següents.

- re.`search()`

Busca a través d’un *string* si hi ha alguna coincidència amb el patró. Si és que sí, retorna un objecte coincident (*match object*) amb informació.
```py
re.search('r.', 'pau rebull robert')
# <re.Match object; span=(4, 6), match='re'>
```

- re.`findall()`

Busca tots els substrings que coincideixen amb l’expressió regular, i els retorna com a llista.

- re.`finditer()`

Funciona igual que re.findall(), però retorna el resultat en forma d’iterable.
```py
re.finditer('r.', 'pau rebull robert')
# <callable_iterator at 0x7bcce4d21f60>
```

És una funció útil quan hi ha més d’una coincidència i es vol aplicar algun mètode a cada una d’elles.
```py
iterator = re.finditer('r.', 'pau rebull robert')

for m in iterator:
  print(m.span())

# (4, 6)
# (11, 13)
# (15, 17)
```

Una manera habitual de treballar amb les expressions regulars és desant-les en variables. Quan una RE es desa, cal compilar-la abans de cercar coincidències, el que s’aconsegueix amb el mètode `re.compile()`.

El resultat és un objecte de classe *Pattern*.
```py
p = re.compile('[a-z]+')

print(type(p))
# <class 're.Pattern'>
```

Sobre aquest objecte *Pattern* s’apliquen els diferents mètodes de cerca, especificant la cadena que es vol cercar com a argument. Les coincidències, que son un objecte de tipus *Match* o tipus *list*, també poden emmagatzemar-se en una variable.
```py
m = p.search('pau rebull robert')
m
# <re.Match object; span=(0, 3), match='pau'>

print(type(m))
# <class 're.Match'>
```

Sobre aquest objecte poden aplicar-se mètodes d’extracció d’informació.
```py
m.group()
# 'pau'

m.start()
# 0
m.end()
# 3

m.span()
# (0, 3)
```

Un dels mètodes més rellevants és el de grups.

Per crear un grup, es situa entre parèntesis una part del patró.
```py
patro = r'(\d{5})-(\w+)'
# Primer grup: \d{5}
# Segon grup: \w+
```

Per recuperar el contingut dels grups cal fer ús de la funció `search`, que permet obtenir un objecte *Match* amb informació de cada grup. Amb el mètode `groups()` es pot consultar cada grup, sent l’índex 0 la coincidència sencera.
```py
text = '08015-BADALONA'

coincidencia = re.search(r'(\d{5})-(\w+)', text)

coincidencia.group(0)
# '08015-BADALONA'

coincidencia.group(1)
# '08015'

coincidencia.group(2)
# 'BADALONA'

coincidencia.groups()
# ('08015', 'BADALONA')
```

Python permet assignar un nom a cada grup amb la sintaxi (?P\<nom\>patró). Assignat un nom, es poden recuperar els grups per aquest.
```py
patro = r'(?P<codi>\d{5})-(?P<municipi>\w+)'

coincidencia = re.search(patro, text)

coincidencia.group('codi')
# '08015'

coincidencia.group('municipi')
# 'BADALONA'
```

Alternativament, es poden agrupar parts del patró però sense necessitat de recuperar-ne el contingut, generant grups no capturadors. En aquest cas, cal definir-lo com a (?:patró).

Finalment, la funció `re.split()` i la funció `re.sub()` permeten dividir o substituir una cadena de caràcters segons un patró concret.

La funció `split()` permet separar un text segons una expressió regular, pel que és més flexible que el mètode str.split(). Ara bé, el patró identifica quin caràcter fa de separador i es vol eliminar, NO allò que es vol conservar de la cadena original.
```py
re.split(r'\W', 'pau rebull robert') # qualsevol caràcter que no sigui alfanumèric ni _
# ['pau', 'rebull', 'robert']

re.split(r'\W', 'pau rebull robert.') # el separador final també el compta i conserva el fragment buit que correspon darrera seu
# ['pau', 'rebull', 'robert', '']
```

Si s’afegeix un parèntesi al patró, actuen de capturadors i el separador també serà inclòs en el resultat. Això pot ser útil quan es vol dividir un text sense perdre els delimitadors originals.
```py
re.split(r'(\W)', 'pau rebull robert')
# ['pau', ' ', 'rebull', ' ', 'robert']
```

La funció `sub()` retorna un string obtingut de la substitució de la coincidència més a l’esquerra del patró per un conjunt de caràcters substituts. El paràmetre *pattern* especifica el patró de cerca, el paràmetre *repl* especifica els caràcters substitutoris, i el paràmetre *string* especifica el conjunt de caràcters sobre els que es busca.
```py
re.sub(pattern=r'\W', repl='@@', string='pau rebull robert')
# pau@@rebull@@robert
```

El paràmetre *count* indica el nombre de coincidències per substituir; per defecte son totes. Aquestes es fan d’esquerra a dreta.
```py
re.sub(pattern=r'\W', repl='@@', string='pau rebull robert', count=1)
# pau@@rebull robert
```

Quan l’argument de substitució repl és un string, les seqüències d’escapament s’interpreten i s’executen.
```py
print(re.sub(pattern=r'\W', repl='\n', string='pau rebull robert'))
# pau
# rebull
# robert

re.sub(pattern=r'\W', repl=r'\\n', string='pau rebull robert')
# pau\nrebull\nrobert
```

És una funció de gran utilitat per netejar i normalitzar dades.

És en les substitucions amb expressions regulars on els grups de patrons prenen més rellevància.

Un flux habitual de treballar és aquest emmagatzematge de variables explicat i després comprovar si hi ha algun valor *None* o algun tipus d’error.
```py
p = re.compile('[a-z]+')

m = p.search('pau rebull robert')

if m:
  print('Coincidència trobada: ', m.group())
else:
  print('Sense coincidències')

# Coincidència trobada:  pau
```

La compilació prèvia no és un requisit necessari, ja que les funcions del mòdul re (search(), findall(), sub()...) ja fan la compilació un cop son cridades. Per tant, per fer cerques puntuals, compilar explícitament no aporta una eficiència del codi, però si cal utilitzar un mateix patró diverses vegades pot ser útil tenir-lo desat en una variable compilada.

### Aplicació al cadastre
fvcdsvfs
