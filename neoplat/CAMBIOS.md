# Cambios

Cada versión del kit, de la más nueva a la más vieja. La versión sube cada vez
que se cambia algo que se reparte, y va en el nombre de los paquetes
(`neoplat-kit-1.69.zip`) y en `ngplat --version`: así se sabe qué se está
probando sin abrir nada.

## 1.69

**La Jaguar perdia uno de cada dieciseis fotogramas al hacer scroll, y el
arreglo llevaba meses escrito en el propio archivo.**

Lo vio quien miraba el trailer: «el trailer con cielo rojo parpadea la imagen».
No era el montaje. Contando los fotogramas de un solo color que suelta el
emulador: **6,3% andando, 0% parado y 0% en la pantalla de titulo**. Que
fallara solo moviendose, y no en una pantalla fija, es lo que senyalaba al
culpable.

El Object Processor de la Jaguar **gasta** la lista de objetos segun la pinta:
va restando de la altura de cada objeto y sumando a su direccion, asi que al
acabar la pantalla la lista ya no sirve para la siguiente y el juego la vuelca
otra vez cada frame. Si un frame tarda mas de un retrazo, el retrazo pasa
**mientras el juego todavia esta pensando**: el chip recorre una lista ya
gastada y no dibuja nada. Ese fotograma sale entero del color de fondo.

Esto ya se habia encontrado conduciendo, donde pasaba uno de cada dos y se veia
a la legua, y se arreglo entonces con una interrupcion de retrazo y una tercera
copia de la lista -la maestra- que la rutina vuelca de una pieza. **El error
fue dejar ese arreglo encendido solo para la vista de carretera.** El peligro
no es la carretera: es tardar mas de un retrazo, y eso le pasa a cualquier
juego en cuanto le toca un frame caro. CIELO ROJO, con sus cuatro capas de
parallax desde la 1.65, se puso justo en ese filo.

Ahora la interrupcion va en todas las vistas. Medido otra vez: **0% andando**.
Y de paso se va codigo en vez de anyadirse: el `np_esperar_retrazo` que miraba
el contador de linea sobraba, y con el los dos caminos que habia que mantener.

La prueba nueva, `tests/test_jaguar_frames.py`, cuenta los fotogramas de un
solo color en tres sitios -titulo, parado y andando- porque este fallo **no se
ve en una captura suelta**: sale bien una de cada dieciseis. Esta falsificada:
con el arreglo quitado da 6,3 y falla; con el puesto da 0 y pasa.

## 1.68

**El kit se publica, y para publicarse hace falta un nombre que se lea.** De
cara afuera pasa a llamarse **68000 Engine**: es lo que dice la portada de los
dos manuales y lo que dira la pagina de descarga. Por dentro no cambia nada
—las carpetas, los paquetes y la orden `ngplat` se llaman igual— y la propia
portada lo dice en una linea, para que quien abra el ZIP no crea que se ha
bajado otra cosa.

**Y repasando los manuales salieron dos fallos de verdad.**

El indice en ingles decia que el manual son «twelve documents: the front page
and the ten chapters beside it». Uno mas diez son once, no doce: el numero se
contradecia con su propia cuenta en la misma frase. El castellano siempre dijo
once. Ahora los dos dicen lo mismo.

El otro no era un numero, era un silencio: **el manual en ingles no avisaba de
que el programa habla castellano**. Esta traducido entero, pero el instalador,
el menu de generos, los rotulos del editor, los avisos del compilador y los
dialogos de los juegos de ejemplo estan en castellano y solo en castellano.
Quien lo leyera en ingles se encontraba las pantallas citadas en otro idioma
sin que nadie se lo hubiera dicho. Ahora lo dice el indice, antes de empezar, y
explica que no se pierde nada por ello: las claves del `game.yaml`, las ordenes
y los codigos de error son las mismas palabras en los dos idiomas.

Lo demas del repaso salio limpio, que tambien es noticia: los dos arboles
tienen las mismas secciones una a una, y las cifras medidas —los ciclos por
frame, los KB que deja libres un A500— coinciden archivo por archivo.

## 1.67

**El ZIP de Windows iba sin un solo juego dentro.** Lo dijo quien lo usa: «no
he encontrado el ejemplo». No lo había.

Llevaba los dos programas y su LEEME, y nada más. Así que lo que se descargaba
era **un editor de juegos sin ningún juego que abrir**: al hacer doble clic no
había nada que enseñar —el programa ofrecía crear uno de cero— y la primera
orden que decíamos para probarlo, `ngplat.exe probar cielo-rojo`, no podía
funcionar porque esa carpeta no estaba en ninguna parte.

Ahora van **los cuatro ejemplos** dentro, y van **en la raíz**, al lado del
`.exe`: el programa busca juegos a su lado, así que ahí es donde los encuentra
sin que nadie tenga que mover nada. Son 276 KB sobre dieciséis megas.

El LEEME los lista y dice qué es cada uno, y la orden de ejemplo que da es una
que de verdad se puede escribir.

**Dos pruebas nuevas**: que los ejemplos del ZIP de Windows sean **los mismos**
que los del kit —si alguien añade uno, entra solo— y que cada uno vaya con su
`game.yaml`, porque una carpeta de gráficos sin yaml no es un juego. Y una
tercera que exige que el LEEME **mencione todos los que van dentro**: un LEEME
que manda abrir algo que no viene es peor que no tenerlo.

## 1.66

**Instalar los emuladores sacó un fallo que llevaba escondido desde que se
escribió.** Tres pruebas leían el JSON que imprime un guion quedándose con **la
última línea** de su salida. Y eso está mal: los emuladores escriben por su
cuenta y cuando quieren —PUAE sigue contando lo que abre y lo que cierra
después de que el guion haya impreso lo suyo—, así que la última línea puede
ser cualquier cosa.

No se veía porque con el emulador sin instalar las tres se saltaban solas. El
día que se instaló, saltó una: la que comprueba que **la calzada cae en el
mismo píxel en un A500 y en un A1200**, que es de las que más valen del kit.

Ahora hay una sola función, `json_de()`, que busca de abajo arriba la última
línea que de verdad sea JSON, y la usan las tres. La prueba del AGA pasa, y
pasa habiendo arrancado dos Amigas de verdad.

## 1.65

**La Jaguar dibuja ya sus cuatro capas de parallax**, y los emuladores que
faltaban están puestos.

### Cuatro capas en la Jaguar

Dibujaba una. Ahora dibuja hasta cuatro, y es la única máquina del kit —con el
X68000— donde las cuatro se ven. Aquí no lo decide el chip de vídeo, como en la
Mega Drive, que tiene dos planos y se acabó: lo decide **la memoria**. Cada
capa se lleva su propio trozo de mapa de bits y entra en la lista de objetos
como una entrada más, y de eso el Object Processor no se entera — recorre la
lista en cada línea de barrido, así que cuatro capas son cuatro entradas y cada
una con su X.

El tamaño se mide sobre el nivel que más lleve, y midiendo **lo que miden las
capas de verdad**: una capa de cielo de 96 píxeles de alto no tiene por qué
pagar 224. En CIELO ROJO son 704×352, 242 KB, y el ejecutable se queda en
443 KB de los dos megas.

### Los tres emuladores que faltaban

Estaban sin instalar los cores de **Virtual Jaguar, Genesis Plus GX y PUAE**,
así que seis pruebas se saltaban solas y de las ocho máquinas sólo se
demostraba que arrancan cinco. Ya están, y las pruebas de máquina pasan de 7
saltos a 7 con las tres corriendo.

### Y la prueba que mide el parallax en la pantalla

Que un juego **declare** cuatro capas no quiere decir que se dibujen cuatro, y
que se dibujen no quiere decir que se muevan a velocidades distintas. Esto
último no se ve en ninguna parte: hay que mirar la pantalla. Así que
`tests/test_parallax.py` arranca CIELO ROJO en la Jaguar, anda y mide cuánto se
desplaza cada franja, correlando fila a fila y quedándose con la mediana.

Sale **0, 4, 8, 12 y 16 píxeles** —la última es el suelo, que va con la
cámara—, que es exactamente lo que declaran las velocidades `0.08`, `0.22`,
`0.45` y `0.75` sobre los 18 píxeles que corre la cámara.

**Y la lección, que costó entenderla.** La primera versión andaba noventa
frames y daba números que parecían razonables y no lo eran: pasaba igual con el
parallax apagado. El motivo es que **las capas son dibujos que se repiten**: los
árboles caen cada veintidós píxeles, así que un desplazamiento de cuarenta y
cinco correlaciona igual de bien que uno de uno. Doce frames son dieciocho
píxeles de cámara, menos de lo que mide el dibujo más apretado, y ahí ya no hay
dos respuestas posibles. Con una sola capa la medida sale 0, 0, 16, 1, 16 y el
orden se rompe: por eso ahora la prueba falla cuando tiene que fallar.

## 1.64

**La música sonaba mal, y era culpa del render.** Lo dijo quien lo usa y tenía
razón. Tres cosas, y las tres se ven sin oír nada:

- **Se leía la tabla de onda por el punto más cercano, sin interpolar.** Una
  tabla de 512 puntos leída a saltos es muestrear una curva con armónicos por
  encima de Nyquist: esos armónicos **se pliegan** hacia abajo y salen como un
  zumbido metálico que no es de ninguna nota. Ahora se interpola entre los dos
  puntos y se calculan **cuatro muestras por cada una** que sale, promediando.
- **Salía a 8 bits usando media escala.** Lo de «8 bits como Paula» era un
  error de concepto: lo que es de 8 bits en aquellas máquinas son **las
  muestras de la tabla de onda**, no la salida. Sacar el WAV a 8 metía un ruido
  de cuantización que el Amiga no tenía, así que sonaba *peor* que la máquina.
  Ahora va a **16 bits y 44.100**, aprovechando el rango entero; con
  `--bits 8` se saca de 8 para ver la tabla en crudo.
- **Las notas eran planas.** Ahora tienen envolvente: arrancan en cuatro
  milésimas, caen un poco mientras duran y se apagan en ocho. Una nota que
  empieza y acaba de golpe suena a sirena, no a instrumento.

### Y las tres canciones, reescritas

El fallo de las primeras era de escritura, no de render: **el bajo arpegiado
iba a cuatro frames por nota**, quince notas por segundo. Demasiado lento para
que el oído las junte, así que lo que se oía era un bajo dando tumbos en vez de
un acorde.

Ahora van a **un frame por nota**: el arpegio cambia sesenta veces por segundo
y un ciclo de tres notas da veinte acordes por segundo. Eso ya no se oye como
notas sueltas. Es el truco del C64 y del Amiga, y es lo que hace que dos
canales suenen a banda. A ese paso, una semicorchea son seis pasos y un compás
noventa y seis, así que las melodías se escriben en semicorcheas y se
multiplican.

Las tres pasan de cinco segundos de bucle a **doce con ocho**, con ocho
compases de recorrido armónico de verdad en vez de cuatro repetidos.

**Dos pruebas nuevas** y las de antes al día: que el pico aproveche el rango
—se quedaba a la mitad— y que `--bits 8` siga sacando un WAV de ocho. La que
mide que `la4` da 440 Hz ahora lee bien los dos formatos: de 8 bits el WAV las
guarda **sin signo** y de 16 **con signo**, y leer unas como las otras no da un
error, da medidas sin sentido.

## 1.63

**El tracker ya crea canciones, y la música se puede oír fuera del navegador.**
Las dos cosas que le faltaban a lo de la versión anterior.

### Canción nueva

Botón nuevo en el tracker: pide un nombre, añade la canción en silencio al
final de la lista y te deja el cursor dentro. Hay que tocar **dos sitios y no
uno** —el modelo, que son las notas tal cual se escriben, y lo ya compilado, de
donde salen el nombre y lo que suena—, porque el nombre sólo vive en el segundo:
en el `game.yaml` es la clave del bloque y en el modelo no hay dónde guardarlo.
Y el escritor del yaml ahora **crea el bloque de la canción si no existe**; sin
eso, lo que acabaras de componer se escribía en ninguna parte y se perdía al
guardar.

Dos canciones no pueden llamarse igual: en el yaml serían una sola y la segunda
se comería a la primera.

### `ngplat sonar`

```bash
ngplat sonar mijuego --todas --salida musica/
```

Saca cada canción a un `.wav`. No es un sintetizador nuevo: las notas las
compila el mismo `sonido.py` que llena las ROMs y la onda sale de `fm.onda()`,
la misma tabla con la que tocan el Amiga, el A1200 y el CD32. En esas tres, lo
que se oye en el `.wav` es **literalmente** lo que toca la máquina; en la Neo
Geo o la Mega Drive el chip es otro y el timbre no sale idéntico, pero las
notas, los tiempos y el volumen sí.

Sale en **8 bits y mono**, que no es una limitación nuestra: es lo que daba
Paula, el chip del Amiga. Ruido de cuantización incluido.

### Tres canciones nuevas en CIELO ROJO

`cielorojo` (el tema, La menor con el bajo arpegiado), `lahuida` (Re menor a
tres frames por paso: veinte notas por segundo) y `elguardian` (Mi frigio y el
tritono, el intervalo que la Edad Media llamaba *el diablo en la música*).

Las tres usan el mismo truco, que es el de siempre con dos canales: **el bajo
desarma el acorde y lo toca nota a nota muy rápido**, y lo que se oye son tres
notas donde sólo hay dos.

**Doce pruebas nuevas.** Las que valen miden el sonido que sale: que `la4` dé
**440 Hz** y la octava de arriba el doble —por autocorrelación, porque contar
cruces por cero da el triple en una onda de FM, que no es una cuadrada limpia—,
que un silencio salga **callado de verdad** y que ninguna canción se pase del
rango y chasque. Dos más abren el preview en un Chromium y exigen que una
canción creada en el tracker **llegue al `game.yaml`** con las notas escritas.

Y una cosa que encontró el propio tracker mientras se escribían las canciones:
`-:1` no es una nota. Un silencio no lleva duración, y la rejilla lo dijo antes
de que llegara a ningún sitio.

## 1.62

**CIELO ROJO: el ejemplo de la bestia.** Un lateral de espada y capa en un
páramo al atardecer, al estilo de *Shadow of the Beast* (Psygnosis, Amiga,
1989). Es el cuarto ejemplo del kit, y se abre como los demás:

```bash
ngplat probar examples/cielo-rojo
```

De aquel juego no se copia ningún dibujo. Se copian **las tres decisiones** que
hacían que se viera así:

- **el cielo rojo**, con el sol enorme y bajo y todo lo demás recortado en
  negro contra él. Aquello no podía pintar luz, así que pintaba siluetas;
- **capas y capas**: cuatro planos de parallax, cada uno más rápido que el de
  detrás. La sensación de fondo no la da el dibujo, la da la **diferencia**
  entre lo que corre cada capa;
- **el bicho es grande**: el protagonista ocupa 32×32 en vez de los 16×16 de
  los demás ejemplos. Cuatro veces más tiles y cuatro veces más que mover, y a
  cambio se le ve la cara.

Va sobre el género `castlevania`, porque su física es la que hace falta y ya
estaba hecha: **se pega, no se pisa**, el salto no se corrige en el aire y un
golpe te tira para atrás. Con simas a los lados, eso último convierte cada
enemigo en un problema de sitio y no de botones.

**Y la verdad incómoda, que el propio `ngplat compilar` te dice una por una:
las cuatro capas sólo se ven en la Neo Geo y en el X68000.** La Mega Drive, el
Amiga, el A1200, el CD32 y la Jaguar dibujan **una** —se quedan con el cielo—,
y el Atari ST, con cámara de scroll, no dibuja ninguna. No es un fallo del kit:
un plano de parallax se paga en hardware y cada máquina tenía el suyo. El juego
se juega igual en las ocho; lo que cambia es cuánto fondo se mueve.

**Los dibujos.** Los del héroe y los del guerrero de sombra salen de una hoja
de sprites que trajo quien usa el kit, bajada a 32×32 y a quince colores, que
es lo que cabe en la paleta de estas máquinas. El guerrero de sombra **es la
misma figura, apagada**: en un juego de siluetas, que lo que venga a por ti sea
tu propia sombra es la idea entera. El resto —el cielo, las cuatro capas, el
suelo, la espada y lo que se coge— sale de `tools/ngplat/art_bestia.py`.

**Diez pruebas nuevas.** Las dos que importan son propias de este ejemplo: que
las cuatro capas estén en orden y **cada una corra más que la de detrás** —se
rompe sin que nadie se entere con sólo cambiar un número—, y que cada capa
**case consigo misma** al repetirse, porque se pegan en bucle mientras el
escenario se desliza y una costura se ve cada vuelta. Las demás exigen que el
proyecto cargue sin un solo aviso, que ningún dibujo se pase de quince colores
y que el ejemplo pase por el generador de **las ocho máquinas**.

## 1.61

**Un tracker para escribir la música.** Pestaña nueva en el editor: los pasos
hacia abajo, las dos pistas en columnas y las notas con el teclado, como en
cualquier tracker desde el Soundtracker del Amiga.

```
      pista 1 - melodía    pista 2 - acompañamiento
 000  do4                  do3
 001  mi4                  -
 002  sol4                 do3
 003  mi4                  -
```

Se escribe con `z s x d c v g b h n j m` —las doce notas de una octava, con
las negras donde están las negras de un piano— y la fila de arriba
(`q 2 w 3 e r 5 t 6 y 7 u`) es la octava siguiente. `-` pone un silencio, `*`
alarga la nota de arriba, las flechas mueven, `Tab` cambia de pista e `Intro`
toca desde donde estés. Cada nota suena al escribirla, y mientras toca **la
fila por la que va la canción se pone verde**.

**Y lo que hace que esto sea barato: el tracker es una vista, no un formato.**
Lo que se escribe en la rejilla son las dos mismas líneas de notas del
`game.yaml` que ya había. No hay fichero de música aparte, ni formato nuevo, ni
nada que añadir al motor: por eso lo que compongas aquí compila en las ocho
máquinas sin que el tracker sepa que existen, y por eso la pestaña de sonido de
al lado sigue valiendo y las dos ven lo mismo.

De ahí sale también la regla que más se agradece: **abrir una canción en la
rejilla y guardarla sin tocar nada no cambia ni una coma del game.yaml**, y
tocar una pista no reformatea la otra. Lo que salga en el diff es lo que hayas
hecho.

**Diecinueve pruebas nuevas**, y casi todas son la misma pregunta: *¿lo que
entra sale?* La que más vale coge las canciones de los ejemplos y ciento veinte
canciones al azar, las fuerza a pasar por la rejilla y compara **lo que suena**
—los hercios y las duraciones, paso a paso, contra `sonido.py`, que es quien
manda—. Otras tres abren el preview **en un Chromium de verdad**, se van al
editor, pinchan una celda, escriben una nota con el teclado y exigen que
aparezca en el `game.yaml`, que la fila verde vaya bajando y que no salte ni un
error de JavaScript por el camino.

Dos cosas que encontraron esas pruebas mientras se escribían, y que son el
motivo de que estén:

- una nota larga a caballo entre dos compases se partía en dos al guardar, y
  eso **cambia la canción**: lo que suena no es una nota larga, son dos notas
  repetidas. Una barra de compás es una raya para leer, no un corte;
- y la rejilla dejaba escribir `do0`, que se entiende pero son 16 Hz y no la
  toca ninguna de las ocho máquinas. Ahora pregunta al compilador antes de
  dejarte escribir una nota, en vez de dejar que te enteres media hora después
  al construir la ROM.

## 1.60

**`127.0.0.1 rechazó la conexión`.** La ventana ya salía —1.59 arregló que
encontrase Edge—, y dentro salía eso. Este es el fallo bueno, y llevaba ahí
desde 1.56.

**Qué pasaba, y es bonito.** Edge y Chrome, cuando ya hay uno corriendo con el
mismo perfil, **no abren la ventana ellos**: le pasan la orden al proceso que
ya estaba y el que acabas de lanzar **se muere en el acto**. Y lo que NeoPlat
vigilaba para saber si habías cerrado la ventana era justo ese proceso. Así que
lo veía morir al segundo, daba la ventana por cerrada y **paraba el servidor**.
La ventana sí se abría —la abría el otro Edge— y dentro no había nadie
escuchando.

Y pasaba **siempre**, porque tener un Edge abierto es lo normal. Lo raro era
que funcionase.

**Cómo se ha arreglado.** Lo que se vigila ya no es el proceso, que miente,
sino **la página**, que es la única que sabe de verdad si sigue abierta: manda
un latido cada tres segundos y el servidor se para cuando deja de latir. El
proceso del navegador cuenta sólo como una señal más, para el caso de una
página que no late —un editor de otra versión, un navegador sin JavaScript—, y
sobre todo:

> **nunca se para el servidor antes de haber servido el editor una vez.**

Esa línea sola ya habría evitado el fallo: parar el servidor cuando nadie ha
llegado a cargar la página es, por definición, dejar a alguien con la conexión
rechazada.

Veinte segundos de silencio son seis latidos perdidos: no es un tropiezo, es
que la ventana se ha ido. Y mientras el proceso del navegador siga vivo, el
silencio no cuenta, así que una compilación larga no puede matar al servidor
que la está haciendo.

### Y un registro, que debía existir desde el principio

`NeoPlat.exe` escribe ahora un **`NeoPlat-registro.txt`** a su lado —o en la
carpeta temporal, si ahí no se puede escribir— con qué navegador eligió, en qué
dirección está sirviendo, qué proceso abrió, cuándo se murió y por qué paró. Si
algo falla, el cuadro de diálogo dice dónde está apuntado.

Esto existe por tres versiones de arreglar a ciegas. Sin consola, un fallo que
sólo le pasa a quien lo usa no deja ningún rastro, y lo único que llegaba de
vuelta era «sigue fallando». Ahora llega un fichero.

**Nueve pruebas nuevas.** La que importa lanza el editor con un «navegador» que
escribe la dirección y **se muere inmediatamente** —que es exactamente lo que
hace Edge al traspasar— y exige que el servidor **siga en pie**. Contra 1.59
esa prueba falla. Su pareja exige lo contrario: que al dejar de latir la página,
el servidor se vaya detrás, para no dejar un proceso colgado. Las demás miran el
latido (que cuente, que sin la clave no cuente, que la página sólo lata cuando
está servida desde el servidor) y el registro (dónde escribe, qué hace si no
puede, y que no reviente nunca).

## 1.59

**Ahora se le pregunta a Windows dónde está Edge, y si no sale, se dice.** El
editor se abría en una pestaña normal, con su barra de direcciones, en vez de
en su ventana. Y lo peor no era eso: era que **no había manera de saber por
qué**.

**Qué pasaba.** El navegador se buscaba sólo en `%ProgramFiles%` y en el PATH.
Eso falla en más sitios de los que parece: una instalación en otra unidad, una
variable de entorno que no ha llegado hasta el programa, un Edge puesto sólo
para un usuario. Y cuando no se encontraba, el aviso que lo explicaba salía por
la consola… que en `NeoPlat.exe` **no existe**. Así que lo único que se veía
era una pestaña abriéndose, sin una palabra.

Peor aún: *no encontrar Edge* y *encontrarlo y no poder arrancarlo* se veían
exactamente igual desde fuera, y son cosas distintas —una se arregla
instalando Edge y la otra no—.

**Cómo se ha arreglado.** Tres cosas:

- **se le pregunta a Windows.** La lista `App Paths` del registro es la que usa
  el propio sistema para resolver `msedge` cuando lo escribes en Ejecutar: es
  la respuesta buena, sea donde sea que esté instalado. Se mira en la rama del
  usuario y en la de la máquina, pidiendo la vista de 64 bits para no leer
  media verdad en `Wow6432Node`. Las rutas de `Program Files` se quedan detrás,
  de respaldo, y ahora incluyen `%ProgramW6432%`, `%SystemDrive%` y un `C:\`
  a pelo, para el caso de que no quede ni una variable de entorno en pie;
- **el aviso llega.** `NeoPlat.exe` le pasa al kit por dónde avisar, así que lo
  que antes se perdía en una consola inexistente **sale en un cuadro de
  diálogo**: qué ha fallado, y qué hacer —la variable `NEOPLAT_NAVEGADOR` y la
  orden de abajo—;
- **y se puede contar desde lejos.** Orden nueva:

  ```bash
  ngplat navegador
  ```

  Saca la lista entera de sitios mirados, en orden, de dónde sale cada uno y si
  hay algo allí. Un programa que se calla lo que ha intentado no se puede
  arreglar desde la otra punta del mundo.

**Siete pruebas nuevas.** Una monta un registro de Windows de mentira y exige
que se lea `App Paths` y que se pida la vista de 64 bits; otra exige que lo que
diga Windows vaya **antes** que una ruta adivinada; otra distingue los dos
motivos —que no esté y que no arranque—, que es lo que no se podía distinguir;
y otra comprueba que el lanzador sin consola le dice al kit por dónde avisar,
que era el agujero por el que se caían todas las explicaciones.

## 1.58

**El enlace del editor ya contesta.** En 1.57 `NeoPlat.exe` abría su ventana y
lo que salía dentro era un enlace muerto. La ventana no tenía nada de malo: el
que no llegaba a arrancar era el servidor que hay detrás.

**Qué pasaba.** En Windows, un programa enlazado **sin consola** arranca sin
flujos estándar: `sys.stdout` y `sys.stderr` no son un sitio vacío donde
escribir, son **None**. Y entonces una línea tan tonta como
`sys.stdout.isatty()` —la que decide si los mensajes van con color o sin él— no
es que no escriba nada: **revienta**. El editor abría la ventana, iba a decir
«servidor en 127.0.0.1:…», se moría en esa línea y no atendía una sola
petición. Lo que veía quien hacía doble clic era el navegador diciendo que no
puede acceder al sitio.

Tiene su gracia que el fallo estuviera en el código de poner colores, que es lo
primero que sobra en un programa sin consola.

**Cómo se ha arreglado.** Dos cosas, y las dos hacían falta:

- donde Windows no pone nada, el lanzador **pone algo** antes de importar el
  kit: una salida de pega que no escribe en ninguna parte —no hay dónde— pero
  **se queda con las últimas líneas**. Así el kit entero puede seguir
  escribiendo como escribe en cualquier otro sitio;
- y si algo falla, esas líneas salen en el cuadro de diálogo, debajo del error.
  Sin consola no hay registro ninguno: lo último que se estaba haciendo es toda
  la información que va a haber, y ahora se tiene.

Además, las dos líneas del kit que daban por hecho que hay una salida
(`sys.stdout.isatty()` para el color y `sys.stdin.isatty()` para preguntar el
género) ya preguntan antes si la hay.

**Cuatro pruebas nuevas**, y la que importa es de punta a punta y es la que
faltaba: se lanza el editor **sin stdout y sin stderr**, como lo lanza el doble
clic de Windows, y se exige que **el enlace conteste 200**. Mirar que el
programa no reviente no valía: lo que hay que exigir es que sirva. Contra 1.57
esa prueba falla con «el lanzador se ha muerto solo», que es exactamente lo que
pasaba.

**Por qué no se vio antes.** Porque el `.exe` se probó aquí bajo Wine con la
salida enchufada a una tubería, y con una tubería los flujos **existen**. El
caso que falla es justo el que no se puede dar en una terminal: que no haya
ninguno. Ahora eso es una prueba, y se ejecuta en cada cambio.

## 1.57

**El `.exe` del editor ya funciona de verdad.** En 1.56 se construía, pero no
servía: estaba construido **sin diálogos**, y un programa sin consola que no
puede sacar un cuadro de diálogo es un programa que se cierra sin decir nada.
Que es justo lo peor que le puede pasar a quien acaba de hacer doble clic.

**Qué pasaba.** El Python que cabe dentro de un `.exe` de ocho megas es el
*embebido*, y el embebido **no trae tkinter**. El lanzador pedía sus diálogos a
tkinter, así que PyInstaller lo dejaba fuera avisando en una línea del log
—`tkinter installation is broken`— que es facilísima de no leer, y el binario
salía entero y aparentemente bien. `NeoPlat.exe` arrancaba, buscaba juegos y,
en el momento de preguntar cuál abrir o de avisar de un error, se moría en
silencio.

**Cómo se ha arreglado.** Los diálogos son ahora **del sistema**, no de
tkinter: `MessageBoxW` para los avisos y las preguntas y `SHBrowseForFolderW`
para elegir carpeta, llamados con `ctypes`, que sí viene con cualquier Python.
Las dos están en cualquier Windows desde hace treinta años, así que no hay nada
que instalar ni nada que se pueda quedar fuera al empaquetar. Y el `.exe` de
Windows se construye ya **excluyendo tkinter a propósito**, para que el log no
avise de una avería que no existe.

Al elegir el juego tampoco hay ya una lista hecha a mano: con un solo juego al
lado —el caso de siempre, el `.exe` junto a la carpeta— **no pregunta nada**, y
con varios o con ninguno abre el diálogo de carpetas de Windows, que es lo que
un programa de Windows hace aquí. Si la carpeta que eliges tiene cosas dentro y
no es un juego, **no se toca**: se dice y se para. Elegir el escritorio por
error no puede acabar con un `game.yaml` y unos gráficos de ejemplo sembrados
entre los papeles de nadie.

Fuera de Windows —donde esto se prueba— se sigue usando tkinter si está, y si
no, la consola. Ahí siempre hay una.

**Siete pruebas nuevas**, y la que explica el cambio le quita tkinter al
lanzador a propósito y exige que el aviso **salga igual**. Las demás van de lo
que no se tiene que hacer: no preguntar cuando hay un solo juego, no sembrar
nada en una carpeta ajena, no abrir una ventana vacía cuando lo que se ha
pasado no es un juego, y no quedarse esperando una respuesta que nadie va a
dar.

## 1.56

**El editor ya es un programa, y Bruce Lee ya se mueve.** Dos cosas que pidió
quien lo usa, y las dos eran verdad.

### El editor, en su propia ventana

`ngplat probar` lo abría en el navegador: con su barra de direcciones, sus
pestañas, sus marcadores y, en Windows, una ventana negra de consola detrás.
Funciona, pero no se parece a un programa de hacer juegos: se parece a una
página web.

```bash
ngplat app         # el editor, en su ventana
```

Sin barra de direcciones, sin pestañas, con su icono en la barra de tareas y
**parando el servidor al cerrarla**, que es lo que hacía falta: quien abre esto
con doble clic no tiene ninguna consola a la que volver a pulsar Ctrl+C, y un
servidor escuchando para siempre es un proceso colgado y un puerto ocupado la
próxima vez.

En **Windows** el ZIP trae ahora **dos programas**. `NeoPlat.exe` es el editor:
doble clic y sale, sin consola ninguna; si al lado hay un juego lo abre, si hay
varios pregunta cuál y si no hay ninguno te deja crear uno. `ngplat.exe` sigue
siendo el de la línea de órdenes. Son dos binarios y no uno porque **Windows
decide si un programa tiene consola al enlazarlo**, no al ejecutarlo: un solo
`.exe` no puede ser las dos cosas.

**Lo que no se ha hecho, y por qué.** El editor no se ha reescrito. Son quince
mil líneas de JavaScript que dibujan sprites a mano alzada, reproducen
animaciones a 60 imágenes por segundo y juegan el propio juego dentro. Las tres
salidas que había:

- **empaquetar un navegador entero** (Electron, Tauri): entre 150 y 200 MB y
  una cadena de herramientas de node o de rust que el kit no tiene. El kit
  completo —motor, compilador, editor y pruebas— ocupa menos que eso;
- **empotrar WebView2 a mano**: es la vía nativa de verdad, pero hay que
  escribir un anfitrión en C y llevarlo aparte para 32 y 64 bits, y lo que ve
  el usuario es **exactamente la misma ventana**;
- **rehacerlo en tkinter**: meses, para acabar con menos de lo que ya hay.

Así que la ventana la abre Edge o Chrome en su *modo aplicación* (`--app=`),
que es para lo que ese modo existe, con un perfil propio para que no herede las
extensiones ni las pestañas del navegador de todos los días. Edge viene con
Windows 10 y 11, así que no hay nada que instalar; si no está ninguno de los
dos, se abre el navegador de siempre y el programa lo dice en vez de dejarte
mirando una ventana vacía. Con `NEOPLAT_NAVEGADOR` se le dice cuál usar.

**Ocho pruebas nuevas**, y la que importa va de punta a punta: se lanza
`ngplat app` con una ventana de mentira que se muere sola, y se exige que el
servidor **se pare detrás de ella**. Las demás miran la orden con la que se
abre —que lleve `--app=`, que el perfil no sea el del usuario— porque ahí es
donde están los fallos de esto: una opción mal escrita y lo que sale es un
navegador con su barra de direcciones.

### Bruce Lee, con brazos y con cuatro pasos

El héroe del género de kung-fu —el amarillo— tenía **ocho fotogramas y los
brazos pegados al tronco**: a 32×32 y con dos perseguidores encima, lo que se
veía era un bulto amarillo que no decía si estabas pegando, cayendo o trepando.
Y el andar eran **dos** fotogramas, que no es andar: es una vibración.

Ahora son **trece**:

| | antes | ahora |
|---|---|---|
| quieto | 1 | 2, respirando |
| andar | 2 | **4**: contacto, paso, contacto, paso, con los brazos cruzados respecto a las piernas |
| aire | 1 para subir y bajar | 2: subiendo con los brazos en V y las rodillas recogidas, cayendo en aspa |
| puño | una barra horizontal | un brazo con **puño**, el otro recogido y el torso girado |
| patada | una tabla | una pierna con **pie**, y la de apoyo recogida |
| trepar | 1 | 2: las manos se alternan en la cuerda |

Y el torso se ha estrechado a seis píxeles con los brazos **separados por la
línea oscura**, que es lo que hace que la silueta cambie de verdad de un
fotograma a otro.

**Lo que cuesta**: en el Amiga el ejecutable del juego de partida pasa de 195 a
**202 KB** de los 702 que declara (`amiga_ram: 1M`), y en la Neo Geo el frame
más caro se queda en **192.720** ciclos de los 200.000, medido con el banco del
kit. Más fotogramas en una hoja cuestan ROM, no ciclos: el motor dibuja uno por
actor y por frame, haya ocho en la hoja o haya trece. En la Mega Drive son 552
tiles de los 1.344.

Y cinco pruebas más para que el dibujo y el `game.yaml` no se separen: que la
hoja tenga trece, que ninguno salga en blanco, que ninguno sea igual que el de
al lado —dos iguales en una animación es un fotograma de menos— y que el yaml
**los use todos**, porque un fotograma dibujado que nadie pide son KB de RAM
chip tirados.

## 1.55

**El manual, en orden y en dos idiomas.** La documentación eran once ficheros
Markdown sueltos: buenos por dentro, pero sin portada, sin orden y con cifras
que se habían quedado atrás. Ahora son doce documentos con índice, en
castellano y en inglés, y salen **encuadernados en PDF**.

**Lo que estaba mal.** Esto no se arregló de memoria: se comprobó clave por
clave contra el código, y lo que salió fueron **treinta y tantas** correcciones
de cifras caducadas. Las tres peores eran contradicciones dentro de la propia
documentación:

- `docs/jaguar.md` tenía un capítulo entero titulado *Muestras digitales*
  explicando cómo suenan… y veinte líneas después, en «lo que aún no hace»,
  decía que la Jaguar no las toca. Lo segundo era de antes de que se hicieran.
- `docs/neogeo.md` decía que las muestras de la ROM V1 «todavía no se usan»
  mientras el README contaba por dónde van (los canales ADPCM-A del YM2610).
- El README daba el **zoom de sprites** por no usado, y el motor lo usa desde
  la 1.42 para que el tráfico de la carretera crezca seguido.

Y las cuentas, que se habían quedado en versiones viejas del kit: `sonido.md`
abría diciendo «las tres máquinas tocan las mismas notas» cuando son siete,
`atarist.md` se llamaba «la más espartana de las cinco», cuatro documentos
decían «las ocho máquinas» donde son **ocho destinos sobre siete máquinas**, y
el `README` contaba 552 pruebas cuando son 577.

**Y una cosa que no era una cifra.** Tres sitios decían que el juego va a 50
pasos por segundo «como en las demás máquinas» y otro que corre a 60, y las dos
cosas no pueden ser verdad: son **60 en la Neo Geo, la Mega Drive, la Jaguar y
el X68000, y 50 en el Amiga, el A1200, el CD32 y el Atari ST**, que son PAL. Un
salto mide los mismos píxeles en las siete; en las PAL se tarda un sexto más en
darlo. Ahora lo dice la primera página de la referencia, que es donde hacía
falta.

**El índice.** Quien abría el ZIP de docs se encontraba diez ficheros sueltos y
tenía que adivinar el orden. Ahora hay un **[docs/README.md](docs/README.md)**
que dice qué es cada uno, en qué orden leerlos y a quién le sirve, con una
tabla de «busco… está en», y el README principal enlaza los doce de una vez.

**En inglés.** `docs/en/` es el manual entero traducido —7.900 líneas de castellano, 8.000
de inglés—, con
un glosario (`docs/en/GLOSSARY.md`) que fija una palabra inglesa por término
del kit para que la misma cosa no se llame de tres maneras en tres capítulos.
El castellano sigue siendo el original: donde los dos no digan lo mismo, manda
el castellano.

**Y los dos PDF.**

```bash
make manual        # dist/neoplat-manual-es.pdf y dist/neoplat-manual-en.pdf
```

167 páginas el castellano y 169 el inglés, con portada, **índice con números de
página** y los enlaces de un capítulo a otro ya resueltos dentro del PDF —un
`[coche](formato.md#coche)` del tutorial salta a la sección del capítulo de
formato—. Los dos van ahora dentro de `neoplat-docs-1.55.zip`.

Lo hace `tools/ngplat/manual.py`, con un renderizador de Markdown propio, por
lo mismo que el códec de ADPCM y el generador de ISO son de la casa: el
Markdown del manual es poco y conocido, y así `make manual` no pide pandoc. El
renderizador **para en seco** con lo que no sabe convertir en vez de tragárselo,
que un trozo mal puesto en un manual no se nota hasta que alguien lo lee en
papel. De fuera sólo hace falta **WeasyPrint** (`pip3 install weasyprint`), que
es quien pagina y escribe el PDF.

**Y quince pruebas nuevas** (`tests/test_manual.py`), de las que dos importan
más que las demás: que **ningún enlace del PDF apunta a una sección que no
existe** —en GitHub un enlace roto da un 404 y se ve; dentro de un PDF se queda
el texto en negro y no se entera nadie, y ahí cazó dos anclas que apuntaban a
cabeceras renombradas hace versiones— y que la traducción tiene **las mismas
secciones** que el original, capítulo por capítulo: una sección que se deje un
traductor, aquí se ve.

## 1.54

**El coche y la carretera, menos toscos.** Lo contó quien lo jugó: el control
del coche y el movimiento de la carretera eran bastos. Al mirarlo había **tres
cosas distintas**, y ninguna era la cifra del volante.

**La carretera avanzaba a tirones.** Las franjas de la calzada corren rotando
la paleta, y la cuenta de qué franja toca iba **en casillas de 16 píxeles**: a
3,2 píxeles por frame eso es un paso cada cinco frames, o sea que veinticuatro
frames de carretera sólo cambiaban de color **cinco veces**. Ahora la cuenta va
en píxeles y gira un paso cada cuatro: los mismos veinticuatro frames cambian
**dieciocho veces**. Es la misma división con otro número —no cuesta un ciclo
más— y es lo que más se nota de todo esto.

**El volante era un interruptor.** Pulsar ← o → ponía el volante del recto al
tope **en un frame**, y soltarlo lo devolvía a recto en otro. Ahora el volante
**tarda en girar**: de serie cuatro frames de ida y cuatro de vuelta, que es lo
que separa un coche de un botón. Se ajusta con `respuesta:` en `coche:` —el
tacto—, y de fábrica vale la cuarta parte de `volante:`, así que quien no la
escriba nota el cambio sin tocar nada.

Medido en el gemelo, a 3,2 píxeles por frame, doce frames pulsando derecha:

```
antes   ladeo 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0
ahora   ladeo 0 0 0 0 16 32 48 64 64 64 64 64 64 64 64 64 48 32 16 0
```

**Y la línea que se traza es la misma.** Esto no es un detalle: la regla del
género —y lo que dicen las docs— es que lo que el coche se desplaza de lado
**por cada fila de carretera** no depende de a cuánto vayas, o sea que frenar no
traza más fino. El primer intento contaba el giro **en píxeles** y rompía esa
regla mientras durara el giro; lo cazó `tests/test_carretera.py` antes de que
saliera de aquí. Lo que se guarda ahora es **cuánto está girado el volante**
—de -64 a +64— y los píxeles salen de multiplicarlo por la velocidad, así que
la cuenta sale igual en **cada frame** del giro. La prueba lo comprueba frame a
frame a cinco velocidades distintas, y no sólo al final.

**Y el borde de la carretera daba quiebros.** El eje de la calzada se suaviza
al cargar el nivel para que las filas no salten de una a otra, pero el mapa lo
da en escalones de media casilla y con una sola pasada quedaba un rizo con el
periodo del escalón. Con dos pasadas el mismo desplazamiento se reparte:

```
antes   eje  7  0  0 -3 -4 -6 -6 -7     (un quiebro de 7 px y dos filas quietas)
ahora   eje  4  2  2  0 -3 -4 -5 -6
```

Es al entrar en una curva del circuito de ejemplo, y lo desiguales que son los
pasos en ocho filas baja de **14 píxeles a 10**. No cuesta un frame: el eje se
monta al cargar el nivel, no por frame.

**Lo que cuesta.** En el Amiga, nada: el ejecutable del juego de partida de
carreras sigue midiendo **189 KB de los 190** que deja libres un A500 de serie,
los mismos que antes. En la Neo Geo, que es la única máquina con un presupuesto
de ciclos que se pueda contar, un frame de carretera pasa de **172.500 a
180.500 ciclos** de los 200.000 que da la consola: son 8.000 más, y salen de
que la calzada más suave tiene más valores distintos que dibujar. Sigue
cabiendo.

> **Y lo que ya no cabía.** Midiendo esto salió una cosa que no tiene que ver
> con este cambio: en la Neo Geo el juego de carreras **ya se pasaba de
> presupuesto** en los frames en los que entra una fila nueva de fondo, y se
> pasaba igual en la 1.53. Medido con el banco del kit, trescientos frames
> conduciendo: el suelo va por 180.000 ciclos, pero esos frames suben a
> **250.000 y pico** —255.000 en la 1.53, 261.000 ahora— y ahí la consola
> pierde el frame. La prueba de ciclos del kit sólo mira el juego de
> plataformas, que sí cabe (196.626 de 200.000), y por eso nunca había salido.
> Es un fallo del género en esa máquina, apuntado para arreglarlo aparte: no se
> toca aquí porque arreglarlo es rehacer cómo se mete el fondo, y eso no es
> pulir el volante.

## 1.53

**Del agua ya se sale.**

Dos cosas que contó quien lo jugó, y las dos eran verdad:

**Arriba no subía.** Dentro del agua sólo se subía brazeando, y lo primero que
prueba cualquiera que se cae a una charca es darle a arriba. Ahora **arriba
sube** mientras lo aguantes, a la velocidad a la que se nada (`subida_agua`, que
si no lo pones vale lo mismo que `velocidad_agua`). Al soltarlo se sigue
subiendo unos píxeles por lo que se llevaba y después tira el agua: subir se
siente como nadar y no como pulsar un interruptor.

**Y la brazada de salir se cancelaba al frame siguiente.** Éste era el fallo de
verdad. Con la cabeza fuera la brazada vale `salto_agua` —el impulso con el que
uno se sube a la orilla—, pero la flotación de la superficie cortaba **toda**
subida que no fuera la brazada de ese mismo frame. Así que el impulso duraba un
frame, al siguiente se quedaba en cero y de la charca no se salía por mucho que
se pulsara. Ahora el motor se acuerda de que estás saliendo y no te corta hasta
que el impulso se gasta.

Medido en el gemelo, desde el borde de la charca del juego de partida: se nada
hacia arriba, se da la brazada aguantando el botón y el héroe **sube a la
orilla** y se queda de pie en ella. Antes se quedaba bobinando en el agua.

Como cualquier salto del juego, la brazada de salir **se corta al soltar el
botón**: eso no ha cambiado y es lo que hace que el salto sea variable. Para
salir del agua hay que aguantarlo.

**El agua no se comparaba entre los dos motores.** La charca está en el mapa
desde la 1.52, pero el mando aleatorio de la prueba de paridad no llega hasta
ella, así que nadar era lo único del motor que nunca se había comprobado en C
contra JavaScript frame a frame. Ahora hay una variante que **empieza dentro
del agua**, y la prueba exige además que la traza pase de sesenta frames mojada:
una variante que no llegara al agua compararía dos motores que no nadan y daría
OK igual.

## 1.52

**La charca ya viene puesta en el juego de partida, y el Amiga dice qué Amiga
hace falta.**

El juego que crea `ngplat nuevo` lleva ahora una charca en el primer nivel,
justo pasados los pinchos: te caes dentro sin querer, que es la mejor forma de
enterarse de que aquí se nada. Hasta la 1.51 el agua venía apuntada y comentada
porque no cabía. Ahora cabe, y está medido en las dos máquinas que apretaban:

- **Neo Geo.** El código del agua son 1934 ciclos por frame y el mapa de la
  charca otros 1930, de los 200000 que da un frame — y el nivel gastaba ya
  198838. No cabían, y la charca se los ha pagado quitando dos cosas de su
  sitio: **una seta**, la del borde del agua (salías escurriendo y te la
  comías), que son casi 4000 ciclos; y **una moneda**, la que quedaba encima,
  que son 2000. El frame más caro gasta ahora **196626**: el juego va a 60
  imágenes por segundo y encima sobran 3374.
- **Amiga.** El ejecutable pasa de 190628 a 193824 bytes, y en un A500 de
  512 KB caben unos 190 KB (194560): entra **por 736 bytes**. Arrancado en un
  A500 emulado de 512 KB, no calculado.
- **Atari ST.** Ésta costó un rato entenderla. Con la charca puesta el ST
  perdía el vblank en la pantalla del principio del nivel —la más cargada— y
  el juego entero bajaba de 50 imágenes por segundo. No se ve: se **oye**,
  porque la música va pegada al frame, y la prueba del emulador la cazó
  pasando de 16 notas de 16 a 10. Lo que costaba no era nadar: era mirar cada
  frame si estabas mojado, que es una consulta al mapa con una multiplicación
  de 32 bits detrás. Así que el compilador guarda ahora **el rectángulo que
  ocupa el agua** de cada nivel y el motor sólo sondea dentro de él: en el
  nivel de partida son cuatro comparaciones de enteros durante el 85% del
  recorrido. Vuelve a 16 de 16, dentro y fuera del agua.

La moneda no se quita por capricho. Donde estaba —dos filas por encima del
agua— no se llegaba: saliendo de una brazada el héroe sube hasta la fila 11,75
y ella está en la 11, así que se rozaba y no se cogía, que es peor que no
ponerla. Y bajarla a la fila del agua, donde sí se pesca nadando, cuesta 3982
ciclos en vez de 2000, porque ahí cae dentro del frame más caro —el jugador
nadando, el agua y ella a la vez— y el nivel se iba a 200690. Medido las tres
veces; es el tipo de cosa que no se adivina.

**Y el agua ya no cuesta nada donde no hay agua.** El compilador marca cada
nivel con `hay_agua` —y con el rectángulo que ocupa esa agua— y el motor lo
mira antes de tocar el mapa: en un nivel seco son una comparación en vez de dos
consultas, 1870 ciclos por frame de vuelta, y en un nivel con charca lo mismo
mientras estés lejos de ella. El estado del agua (dentro, el aire, la cuenta atrás del ahogo) sale
además de `NpPlayer` y pasa a tres arreglos sueltos, con lo que la estructura
vuelve a medir los 72 bytes justos donde gcc la indexa barato.

Conviene dejar dicho lo que **no** costaba, porque se midió esperando otra
cosa: sacar esos tres campos de `NpPlayer` ahorra unos 1000 bytes de código en
el 68000 pero sólo **26 ciclos** por frame en la Neo Geo. El gasto de verdad
estaba en el mapa.

**`amiga_ram:`: a qué Amiga apunta el juego.** Una línea nueva en `juego:` con
`512K`, `1M` o `2M`. No cambia ni un byte de lo que se compila —el `.adf` que
sale es el mismo—; lo que cambia es que el compilador sepa contra qué medir.

El Amiga tiene un fallo que no avisa: si el ejecutable no cabe en la memoria de
la máquina, el disquete arranca, AmigaDOS no puede cargar el juego y en la
pantalla se queda el escritorio. Ni un mensaje, y desde fuera no se distingue
de un disquete roto. Ahora `make` **para** antes de montar el disquete, dice
cuánto ocupa y cuánto cabe, y no deja el ejecutable escrito (si lo dejara, el
siguiente `make` lo vería más nuevo que el `.elf`, se lo saltaría y montaría el
disquete igual). El A1200 y el CD32 no miran esa línea: llevan 2 MB de serie.

Es RAM **chip**, no memoria a secas: el juego se carga entero en chip, así que
la RAM *fast* de una ampliación no le sirve al ejecutable. Por eso la lista
acaba en 2 MB, que es toda la chip que hay en un Amiga.

**El disquete lleva un LEEME dentro** que dice qué Amiga hace falta, que
arranca solo y dónde va el mando. Un `.adf` pasa de mano en mano y acaba en un
Amiga que no es el de quien lo hizo; cuando no arranca, esto es lo que se echa
de menos.

**El emulador prueba la máquina que declara el juego**, no una más grande.
Antes el A500 se probaba siempre con 1 MB: el disquete arrancaba en el banco y
no en el A500 de quien lo jugara.

**Y lo primero que encontró esa comprobación fueron cuatro juegos de partida
que nunca arrancaron en un A500.** Castlevania (193 KB), filmation (197) y
kung-fu (195) se pasaban de los 190 que deja libres la máquina, y en paleta
corta también plataformas (210): el doble plano del OCS lleva dos mapas de bits
en vez de uno, y eso son 20 KB más. Se compilaban, montaban su disquete y no
arrancaban, y desde fuera no había forma de saberlo. Ahora declaran
`amiga_ram: 1M`. Comprobado en un A500 emulado: el de paleta corta da el
escritorio de AROS con 512 KB y el juego con un mega.

Y para que no vuelva a pasar en silencio, una prueba nueva construye **los
veintidós juegos de partida** (once géneros por dos estilos) para Amiga y los
mide contra la máquina que cada uno declara. Cuando falle no será por el
género: será que el motor ya no cabe donde cabía.

**El bot cruza la charca nadando, y ahora se comprueba.** Terminar un nivel no
dice si el agua se cruzó a nado o de un salto por encima. Resulta que el bot la
cruzaba a saltitos —brazeaba siempre, y con la cabeza fuera la brazada vale el
salto entero, así que salía disparado cada pocos frames: catorce frames mojado
en una charca de ocho casillas— y el nivel daba `ok` igual. Ahora brazea sólo
cuando bucea y cuando se atasca en la orilla, cruza en 126 frames dentro del
agua, y la prueba cuenta esos frames.

**La liana tambien deja de cobrar donde no hay lianas.** El paso del pendulo
recorría la lista de bichos del nivel entera cada frame buscando lianas, y eso
lo pagaba todo el juego tuviera lianas ese nivel o no: **4000 ciclos por
frame** de los 200000 de la Neo Geo. Ahora el compilador marca cada nivel con
`hay_balanceo` igual que con `hay_agua`, y un nivel sin lianas no entra ni al
bucle. Es lo que hace que una liana en el segundo nivel salga por 198708 en vez
de por 200650, o sea: de no caber a caber.

**Y en el editor, cavar una charca ya sirve de algo.** El motor mira `hay_agua`
—y ahora el rectángulo— antes de sondear el mapa, y el editor no los
recalculaba: la charca que pintabas se veía y no se podía nadar hasta volver a
compilar. Venía así desde la 1.51 y no lo probaba nadie; ahora sí.

**El estilo de hierro también tiene agua**: cuatro poses de nadar y bucear y
dos casillas, dibujadas con sus seis colores. Y su juego de partida lleva la
misma charca, en la galería del primer nivel.

## 1.51

**Se nada, se bucea y se cuenta el aire.**

Una casilla nueva, `tipo: agua`, y una línea en el jugador, `brazada:`. El agua
no para y no mata: cambia cómo te mueves mientras estás dentro. Se cae mucho
más despacio y con tope de hundimiento, de lado se avanza menos —el agua
agarra— y el botón de saltar deja de ser un salto y pasa a ser **una brazada**
que se puede repetir todas las veces que quieras. Es lo único que te mantiene
arriba.

**Las dos posturas las decide la cabeza, no los pies.** El motor mira dos
puntos: el centro de la caja dice si estás en el agua y el píxel de arriba del
todo si te has sumergido. Con la cabeza fuera estás **nadando** —respiras,
flotas y la siguiente brazada te saca del agua—; con todo el cuerpo dentro
estás **buceando** y el aire empieza a bajar. Son dos animaciones nuevas,
`nadar:` y `bucear:`, con sus fotogramas dibujados en la hoja del héroe (que
pasa de once poses a quince): nadando el cuerpo va cuatro filas más abajo y con
la cabeza fuera, buceando va tumbado y de frente.

**En la superficie el motor te sujeta a flote**: mientras no toques el botón no
subes más. Sin eso la franja de seis píxeles en la que la cabeza asoma se cruza
en dos frames y la postura de nadar no se llegaría a ver nunca —medido: con la
sujeción, de doscientos frames brazeando, sesenta y ocho se pasan nadando en la
superficie—.

**El aire sólo baja buceando** y se rellena entero en cuanto sacas la cabeza:
el agua no es un recurso que administrar, es un sitio del que hay que subir. Al
llegar a cero se pierde un punto de vida en ese mismo frame y otro cada `ahogo`
frames **exactos** (la cuenta se resta y se comprueba, que si no el periodo
sería `ahogo + 1`). Ahogarse se salta la invulnerabilidad, igual que el
desgaste: que un bicho te haya rozado hace medio segundo no para la cuenta
atrás. Con `aire: 0` no se ahoga nadie.

Lo demás se rellena solo a partir de las cifras de tierra —la gravedad dentro
del agua es la cuarta parte, el hundimiento un tercio del tope de caída, la
velocidad dos tercios de la de correr y el impulso al salir el salto de
siempre—, así que **meter agua en un juego es escribir una línea**.

**Una charca se cava, no se apoya.** La superficie tiene que quedar a ras de la
tierra por la que se anda —si no, parece un bloque de agua puesto encima del
suelo— y debajo del fondo tiene que haber roca, porque el agua no te sujeta y
por debajo del mapa se cae uno al vacío. Con dos casillas de hondo basta: con
una no cabe la cabeza debajo y no se llega a bucear.

**Pero no viene puesta en el juego de partida**, igual que el cocodrilo y la
liana que se columpia y por lo mismo. Ese juego tiene que arrancar en un Amiga
500 de 512 KB —donde el sistema da unos 190 KB y quedan unos setecientos bytes
libres—, caber en un disquete de Atari ST y correr a 60 imágenes por segundo en
una Neo Geo que ya gasta 198838 de los 200000 ciclos que da un frame. Y el agua
cuesta, medido: unos 2 KB de código, 1280 bytes de las cuatro poses nuevas del
héroe, varios cientos de las dos casillas del tileset y dos ranuras de
animación en cada actor. Con todo puesto el ejecutable de Amiga pasaba de
193356 bytes a más de 195000 y AROS contestaba «not enough memory available»:
el disquete arrancaba y el juego no llegaba a salir. En un A1200, un CD32, una
Mega Drive, un X68000 o una Jaguar sobra sitio de largo.

Así que el andamiaje deja **las líneas escritas y comentadas** —las tres cifras,
las dos posturas y las dos casillas— y quitarles la almohadilla es todo lo que
hay que hacer; el dibujo (`art.heroe(agua=True)`, `art.tileset(agua=True)`) y la
charca lista para copiar están en `docs/formato.md`. Y no se queda sin probar:
`tests/test_niveles.py` pega el agua tal y como la explican las docs y manda al
bot a cruzar la charca.

**El bot sabe nadar.** El botón de «¿se puede terminar?» del editor le decía
que no a cualquier nivel con un río: el bot se atascaba contra la pared del
agua. Ahora dentro del agua tira hacia delante y brazea, apretando el botón
cinco frames y soltándolo tres. Las dos mitades hacen falta: soltarlo porque el
motor cuenta el pulso y no la tecla —con el botón hundido se da una sola
brazada y uno se va al fondo—, y aguantarlo porque el impulso con el que se
sale del agua se corta al soltar igual que el de un salto; a toquecitos el bot
llegaba a la orilla de enfrente y se quedaba **dos píxeles** por debajo del
borde, que es exactamente el jugador que no entiende por qué no sale de la
charca.

**Y un juego sin agua no paga el agua.** Esto es lo que más trabajo ha dado y
no se ve por ninguna parte. El código del agua son unos 2 KB en el 68000, y la
mecánica añade dos ranuras de animación a cada actor y tres campos al jugador.
Nada de eso parece mucho hasta que se mide: `NpActorDef` va metido dentro de la
definición del jugador y de la de cada bicho, y `NpPlayer` **mide 72 bytes
justos**, que es donde gcc lo indexa barato —lo mismo que ya costó dos mil
ciclos por frame en la Neo Geo cuando el balanceo intentó meter un campo de
más—. Con las dos cosas puestas en todos los juegos, el ejemplo del kit pedía
190,6 KB de RAM chip y AROS contestaba «not enough memory available».

Así que el agua **se borra al compilar**, igual que los cocodrilos y el
balanceo: `NP_HAY_AGUA` y `NP_ANIM_SLOTS` (doce, o catorce con agua) los pone
`ngplat` en un archivo nuevo, `np_ranuras.h`, que lee el propio `np_types.h`.
Va aparte y no en `gamedata.h` porque de esos dos números depende **lo que
miden las estructuras**, y `gamedata.h` llegaba tarde: `np_world.c` incluye
antes `np_world.h`, y en ese orden los tipos ya estaban medidos. Dos `.c` del
mismo juego midiendo distinto es de las cosas que el enlazador no dice y la
máquina sí. Y los tres campos del jugador van también detrás del `#if`, que si
no la estructura pasaba de 72 bytes a 78 y se llevaba 960 bytes de código por
delante con agua o sin ella.

Medido al final: el ejemplo del kit y el juego que sale de `ngplat nuevo` ocupan
**36 bytes menos** que antes del agua, y la Neo Geo gasta los mismos ciclos por
frame.

**El editor enseña las catorce animaciones.** Enseñaba ocho, y las otras seis
—entre ellas las dos del agua— no había forma de verlas ni de tocarlas. La
posición en esa lista **es** la ranura del motor, así que dejarse una por el
camino corría todas las de detrás. Y la paleta de casillas ya sabe decir
«liana», «lento» y «agua» en vez de llamarlas «tile».

## 1.50

**El timbre suena en el Amiga, el A1200 y el CD32.**

`timbres:` lo leían tres máquinas —las que llevan chip de FM— y las otras
cinco lo ignoraban: tocaban las mismas notas con la onda cuadrada que tuvieran.
O sea que el mismo `game.yaml` sonaba a dos cosas distintas según dónde, que es
justo la regla que el kit se impone en todo lo demás.

La solución es lo contrario de lo que parece: **no se imita la FM**. El Amiga no
tiene con qué sintetizarla, pero sí sabe tocar una muestra en bucle, que es de
lo que va un canal de Paula. Así que el compilador **dibuja un ciclo** de la
onda del timbre —dieciséis bytes con signo— y el juego lo toca en vez de la
cuadrada de dos bytes de siempre. Un timbre se convierte en dieciséis bytes.

**Dieciséis, y no otro número.** Sale de Paula, no del gusto de nadie. Un canal
repite un ciclo de N muestras a `periodo = reloj / (Hz × N)` y el periodo no
puede bajar de 124, así que cuantas más muestras tenga el ciclo, antes se queda
sin notas agudas: con 8 se llega a 3575 Hz, con 16 a 1788 y con 32 a 894. La
nota más alta de las canciones del kit es un mi6 —1318 Hz—, así que 32 no llega
y 16 llega con margen; y con dieciséis caben ocho armónicos, de sobra para
distinguir una flauta de un órgano. Por encima del tope la nota se marca y se
toca con la cuadrada, que llega hasta arriba: a esa altura el filtro de Paula ya
se ha comido los armónicos que hacen el timbre.

**Y llega a 64, no a 127.** Es lo que vale la cuadrada de siempre. Con 127 la
música del título sonaba **al doble** que antes —2609 contra 1230, medido en
PUAE— y tapaba los efectos, que van por otro canal; con 64 sale 1301, la misma
de siempre. El timbre cambia la forma de la onda, no lo fuerte que suena.

**Qué se oye.** Se compila el mismo juego dos veces, con todas las pistas en
`flauta` y con todas en `cuadrada`, y se escucha en un Amiga emulado nota a
nota (la mediana de veinticuatro ventanas de media nota):

| timbre | 2º armónico | 3º |
|---|---|---|
| `flauta` | 0,003 | 0,004 |
| `cuadrada` | 0,217 | 0,247 |

La flauta es un seno pelado y la cuadrada lo trae todo: exactamente lo que
dicen ser. Esa es la prueba nueva de `tests/test_sonido.py`, y está comprobada
fallando con el timbre desconectado a mano en el driver —ahí los dos disquetes
dan lo mismo—. Van con ella otras cuatro que sujetan la onda antes de llegar a
ninguna máquina: que los ocho timbres tienen formas distintas, que ninguno se
pasa del tope, que las notas salen afinadas a menos de cinco cents pese a que
el periodo es ocho veces más basto, y que el mi6 cabe.

**Dos cosas que salieron midiendo.**

- **El analizador de las pruebas escuchaba en mono**, y eso mezclaba la melodía
  con el acompañamiento. Paula reparte sus canales por hardware —el 0 y el 3 a
  la izquierda, el 1 y el 2 a la derecha— y el kit pone la melodía en el 0, así
  que ahora se lee sólo la izquierda. Con la cuadrada de siempre el resultado
  pasó de 15 notas de 16 a **16 de 16**.
- **El arranque del disquete no tarda siempre lo mismo.** La sonda esperaba 22
  segundos fijos y el mismo `.adf` unas veces estaba tocando y otras no
  (medido: a los 22 silencio, a los 30 sonando). Ahora **espera a que suene**,
  hasta un minuto.

**Lo que falta.** La Jaguar podría hacer lo mismo —una tabla de dieciséis
entradas le cabe— pero sus ondas las genera el DSP de Jerry en su manejador de
I2S, una cuadrada de siete instrucciones por canal veinte mil veces por
segundo: cambiarla por una tabla es tocar el programa del DSP y volver a medir
su presupuesto de ciclos, y eso no está hecho. El **Atari ST** no puede: su
YM2149 sólo hace ondas cuadradas y no tiene con qué leer una muestra. Las dos
siguen tocando las mismas notas con lo que tienen.

## 1.49

**La carretera, documentada. Y una cosa que la documentación decía y el motor
no hacía.**

El género de conducir estaba terminado en las ocho máquinas desde 1.45 y
**`docs/formato.md` no lo mencionaba ni una vez**. Ni la sección `carretera:`
con sus siete colores, ni `coche:` con sus once cifras, ni `vista: carretera`,
ni `tipo: control`, ni `tipo: lento`, ni `comportamiento: trafico`. Se podía
jugar en ocho máquinas y no había dónde leer cómo se escribe.

Ahora está:

- **`docs/formato.md`**: la vista de carretera entera (qué es el mapa, el
  mando, los tipos de casilla, el tráfico), y dos secciones nuevas,
  [`carretera`](docs/formato.md#carretera) —los colores, por qué van en pares y
  por qué hay que separarlos— y [`coche`](docs/formato.md#coche), con las once
  claves, sus valores de serie y sus topes. De paso, a la tabla de tipos de
  casilla le faltaban también `liana` y `lento`, y a la de comportamientos,
  `trafico`.
- **`docs/tutorial.md`**: «Un juego de conducir», con la idea de la que cuelga
  todo (el mapa es el trazado visto desde arriba), cuánto puede torcer una
  curva, el crono como única vida, el tráfico y los siete colores.
- **`examples/costa-y-montana/`**: el tercer ejemplo del kit, y el primero que
  no es de saltar. Lleva sólo los tres PNG que su `game.yaml` nombra —el coche,
  el rival y las casillas del trazado—, porque aquí la calzada no es un dibujo.

**Y lo que estaba mal.** Escribiendo lo de las curvas salió que el kit llevaba
repitiendo una frase que su propio motor no cumple. Decía el README:

> Cuanto más corres, más volante hace falta *por frame* para seguirla, y de ahí
> sale el género entero: hay curvas que a tope no se pasan.

Pues no. El motor hace estas dos cuentas por frame:

```
vy = velocidad
vx = volante * velocidad / punta
```

Las dos van con la velocidad, así que al dividirlas **se va**: lo que el coche
se desplaza de lado por cada fila de carretera es `volante / punta` y **no
depende de a cuánto vayas**. Frenar no traza más fino. La línea que puedes
seguir es la misma a 6.0 que a 1.0.

Lo que sí es verdad, y es lo que ahora dicen las tres —README, formato y
tutorial— es el número: con los valores de serie son `2.2 × 16 / 6.0 = 5,87`
píxeles de lado por fila, o sea que **la curva más cerrada que se puede seguir
desplaza una casilla cada tres filas**. Y lo que se gana frenando es otra cosa:
el trompo sólo salta si ibas más rápido que `lento:`, así que arrimarse despacio
al quitamiedos no te hace dar vueltas.

Dos pruebas nuevas para que la documentación no se vuelva a separar del motor,
que es lo que había pasado: una hace la división y exige que salgan los 5,87 y
las tres filas; la otra conduce en el motor de verdad a cinco velocidades
distintas —de 1.0 a 6.0— y exige que el desplazamiento por fila sea el mismo en
las cinco. Comprobadas fallando con el volante puesto fijo en vez de
proporcional.

**Lo que sigue sin usarse**: el género de conducir genera `palmera.png` y
`cartel.png` y ninguna plantilla los coloca. Están para quien quiera decorar el
arcén, pero hoy no los pone nadie.

## 1.48

**El juego de conducir no abría en el `ngplat.exe`.**

`ngplat nuevo --genero carretera` creaba el proyecto entero —los dibujos, los
sonidos, el `game.yaml`— y al ir a abrirlo cortaba con:

```
error en game.yaml: se esperaba 'clave: valor' en '{}'
```

La plantilla dejaba la sección de objetos así, porque en un juego de conducir
no hay nada que recoger:

```yaml
objetos:
  # Sin objetos que recoger: aqui lo unico que se gana es tiempo.
  {}
```

Eso es **YAML del bueno** —una colección en línea puesta debajo de su clave— y
PyYAML lo lee sin pestañear. El kit trae además su propio analizador de
repuesto, `miniyaml`, para no depender de nada; y ése no sabía leerlo: esperaba
un `clave: valor` en cada línea del bloque.

De ahí que no lo cazara nadie. La máquina donde se desarrolla tiene PyYAML, así
que el proyecto abría y las **544 pruebas** pasaban. El `ngplat.exe` no lo
lleva —es lo que lo hace un solo archivo sin instalar nada— y ahí no hay
repuesto para el repuesto: el proyecto no abre y lo único que se ve es el error
del analizador.

Arreglado por los tres lados:

- **La plantilla** escribe `objetos: {}` en una línea, que es lo que entienden
  los dos.
- **`miniyaml` ya lee una colección en línea debajo de su clave**, `{}` y `[]`,
  porque el mismo `game.yaml` no puede valer o no valer según lo que tenga
  instalado quien lo abra. Si el kit lo escribe, el kit lo lee.
- **Y la prueba que faltaba**: todo lo que sale de `ngplat nuevo` —los once
  géneros por los dos estilos, veintidós proyectos— se abre **a propósito con
  `miniyaml`**, sin mirar si PyYAML está. Las demás pruebas cargan con
  `load_project`, que usa PyYAML cuando lo hay, así que en la máquina de
  desarrollo un yaml que sólo entiende PyYAML las pasa todas. Comprobada
  fallando con el código de antes, y con el mismo mensaje que salía en
  pantalla.

## 1.47

**Dos fallos que se notan jugando.**

**Arriba del bambú no se llegaba a subir.** Se trepaba por la liana, se llegaba
al final y el jugador se caía hasta el suelo, así que subir no servía de nada.

El motor sí hacía la mitad de lo que había que hacer: al acabarse la liana por
arriba te dejaba **de pie en el borde**, a la altura exacta de la viga de al
lado —el género de Bruce Lee coloca el bambú pegado a una viga y a su misma
altura, y de ahí se sale andando—. Lo que faltaba era lo otro: **debajo de los
pies no había nada**. La casilla que uno pisa al llegar arriba es la punta del
propio bambú, y una liana no frena a nadie, así que al frame siguiente la
gravedad se lo llevaba.

Ahora **la punta de un bambú se pisa**, y sólo la punta: hace falta que la
casilla de encima sea aire. El resto de la cuerda se sigue atravesando —trepar
es pasar por dentro— y quien baja por ella no la nota, porque baja con
`drop_through`, el mismo permiso con el que se atraviesan las plataformas.

Lo de exigir aire encima no es un detalle de más: una liana que **cuelga** de
una viga tiene la casilla de arriba tapada por ella, y ahí no hay punta, hay
techo. Si también se pisara, una cuerda colgada del centro de una viga taparía
el paso justo por debajo —y eso se vio en cuanto se probó: con la primera
versión de la regla, el bot dejó de poder terminar el segundo nivel del templo,
que es justo el que tiene una liana colgando de una viga—.

Va en las dos copias del motor (C y JavaScript, que `test_paridad.py` obliga a
comportarse igual) y también en el bot: el bot planea caídas por una columna, y
si no supiera que la punta la corta, planearía rutas que el juego no permite.
Tres pruebas nuevas en `tests/comportamiento.js`: que arriba se queda de pie,
que desde ahí se anda a la viga, y que una liana colgada de una viga no para a
quien cae por ella.

**Y lo que dibujabas en el escenario no se jugaba hasta recargar el proyecto.**

El editor tiene dos maneras de volver al juego: el botón **"probar el nivel"**
(y Enter), y el botón de modo **"volver a jugar"** (y la tecla **E**). Sólo la
primera llevaba el mapa al motor. La segunda se limitaba a esconder el editor,
así que se volvía a un juego que seguía con el escenario de antes y parecía que
el editor no servía para nada hasta recargar el proyecto entero.

Es que **dibujar no toca el motor**: el lápiz escribe en el modelo del editor y
`DATA` no se entera hasta que alguien llama a `aplicarAlMotor`. Cambiar una
propiedad sí lo llamaba —por eso la física sí se notaba al momento— pero pintar
no.

Ahora el editor sabe si le queda algo por llevar (`editor.pendiente()`, que
compara el escenario de ahora con el que se llevó la última vez) y al volver al
juego, si lo hay, se lleva y **el nivel empieza de nuevo**. Empezarlo hace
falta: el jugador podía estar justo donde se acaba de pintar una pared. Si no
se ha tocado el mapa no se reinicia nada y se sigue jugando donde se estaba.

Cuatro pruebas en `tests/editor.js` y una en el navegador de verdad
(`tests/navegador.py`): pintar una casilla, volver con **E** —sin darle a
Enter— y exigir que el mapa del motor la tenga. Comprobada fallando con el
código de antes: *"al volver a jugar el escenario sigue siendo el de antes"*.

## 1.46

**`--genero vacio`: un proyecto sin juego, para hacerse el suyo.**

Los diez géneros traen un juego hecho, y eso es lo que hacía falta mientras el
kit estaba por demostrar. Pero es lo contrario de lo que quiere quien ya sabe
escribir un `game.yaml` y viene a hacer **el suyo**: de un juego hecho se
empieza **borrando**, y borrando en un archivo de trescientas líneas se rompe
algo —un `spawns:` que nombra un bicho que ya no está, una canción que pide un
nivel que ya no existe— y lo primero que se ve es un error del compilador en
vez de un juego.

Así que hay un undécimo que no es un género: es **no elegir ninguno**.

```bash
ngplat nuevo mijuego --genero vacio
```

Sale lo mínimo que el compilador acepta y se juega: un héroe, un suelo llano y
una meta al final. Ni un enemigo, ni un objeto, ni una nota, ni una capa de
parallax. En la carpeta caen **cuatro archivos**: el `game.yaml`, el
`.gitignore` y los **dos** PNG que el yaml nombra —el héroe y los tiles—. Los
demás dibujos del estilo no se copian —dieciocho, con el de bosque— ni las
muestras de sonido: una carpeta llena de dibujos que no se usan es exactamente
lo que este género viene a quitar de en medio.

Lo que sí trae es **los huecos apuntados**. Al final del `game.yaml` hay una
lista de las secciones que faltan —`enemigos:`, `generadores:`, `objetos:`,
`rompibles:`, `plataformas:`, `fondos:`, `spawns:`, la música, los guiones—,
qué hace cada una y dónde está contada. Una carpeta vacía del todo tampoco ayuda: hay que
saber qué se puede escribir.

El nivel es llano a propósito: una sola fila de almohadillas se entiende de un
vistazo —cada carácter es una casilla— y lo primero que hace cualquiera es
cambiarlo.

Tres pruebas nuevas lo sujetan. Una carga el proyecto y cuenta lo que ve el
compilador: cero enemigos, cero objetos, cero músicas, un nivel, dos PNG y
ninguna carpeta de sonidos. Otra lo pasa por las **ocho** máquinas, porque lo
mínimo tiene que serlo para todas. Y la tercera comprueba la lista de huecos
contra las **tablas del compilador**: si ofrece un comportamiento, un efecto o
una vista que no existe, manda al que empieza derecho a un error, y eso ya
pasaba —la primera versión de la lista traía dos comportamientos inventados
(`saltador`, `tirador`), un efecto que tampoco existe (`invencible`) y dos
vistas que en realidad son géneros—. Encima, el bot del kit lo termina, como
termina los otros diez: un esqueleto que no arranca no vale para empezar nada.

**Tres cosas que salieron al hacerlo.**

- **`ngplat comprobar --sistema jaguar` reventaba.** Con un `KeyError:
  'bytes_mascaras'`, en cualquier proyecto, desde siempre: la línea que imprime
  los dibujos pedía los bytes de las máscaras, y la Jaguar no las tiene —el
  recorte del sprite lo hace el chip de objetos, no el blitter ni la CPU— así
  que no las cuenta. No lo cazaba nadie porque las pruebas del CLI sólo miraban
  Neo Geo, Mega Drive y Amiga; la prueba nueva de las ocho lo encontró a la
  primera.
- **El género `carretera` se anunciaba como el de plataformas.** No tenía su
  propio objeto, así que `genero_de("carretera")` caía en el de saltar: el menú
  de `ngplat nuevo` listaba el décimo como *"plataformas — saltar, pisar
  enemigos y disparar"* por segunda vez, y al crear el proyecto se anunciaba
  igual. Ahora tiene el suyo, y una prueba exige que **cada** género se llame
  por su nombre y que no haya dos que prometan lo mismo.
- **La Neo Geo y el X68000 decían que no dibujan la carretera.** El
  `dibuja_carreteras` de las dos se quedó en `False` cuando se les puso (1.42 y
  1.45), así que al compilar un juego de conducir para ellas salía un aviso de
  que se vería el mapa en vez de la calzada. Se ve la calzada. Ya lo dicen las
  ocho.

Y de paso, lo que decían de más: `docs/jaguar.md` ponía que *"el GPU y el DSP
están sin tocar"* cuando el DSP es el que toca el sonido desde hace versiones
—y se le habían quedado dos *"las otras tres"* y un *"de las cuatro máquinas"*
de cuando el kit tenía cuatro—, y el menú de géneros de `docs/tutorial.md` no
listaba ni el de conducir ni éste.

## 1.45

**La carretera en el X68000, que era la que faltaba: las ocho máquinas la
dibujan.**

Antes de dibujar nada había que arreglar lo de 1.43: **ningún** juego del kit
llegaba a pantalla en px68k. El truco que lo cazó fue dejar de mirar la pantalla
y ponerla a contar: cada paso del arranque pinta `paso * 8` líneas de GVRAM y se
cuentan desde fuera las filas que no son negras. Así se ve hasta dónde llega el
programa sin depender de la paleta ni de qué capa esté encendida —y lo que salió
es que el juego **no pasaba del paso 2**.

Ahí está `_SP_INIT`, la llamada del IOCS ($B0) que prepara el chip de sprites.
**No vuelve.** Depende del Human68k con el que se lance el juego, y con el que
el kit usa para probar se queda dentro para siempre. Tampoco hacía falta: el
chip se enciende con el **bit 9 de `BG_CTRL`**, que el motor ya escribía. Fuera
`_SP_INIT` y `_SP_ON`, y el platformer aparece en pantalla —el mismo binario de
hace dos semanas incluido—.

Y detrás, el segundo: **el scroll de la gráfica no se mueve** escribiendo los
cuatro pares de registros. El CRTC tiene uno por página (R12..R19) y a 16
colores la pantalla es la página 0; escribiendo los cuatro con el mismo valor se
pisa además R20, el modo de memoria del CRTC, y el scroll se queda clavado.
Medido: con R12 solo, la calzada se corre los 200 píxeles que se le piden;
añadiendo R14, R16 y R18, cero.

Con eso, la carretera. La calzada va en la pantalla **gráfica** —la de un píxel
por palabra— y se desliza de verdad **línea a línea**, no de una pieza: el CRTC
avisa con su interrupción de rastreo (R09 dice en qué línea, el aviso llega por
el `GPIP6` del MFP, canal 14, vector $4E) y la rutina se limita a escribir el
scroll del tramo siguiente y apuntar R09 al de después. Los tramos se preparan
en el frame y se cambian de tabla en el retrazo, así que la interrupción nunca
lee una lista a medio escribir. La capa BG se apaga: conduciendo no hay parallax
que elegir, la calzada **es** lo que se ve, y el generador se la pone ahora a
todos los niveles del juego (sin eso ningún nivel pedía capa y la pantalla
gráfica salía vacía).

Una prueba nueva en `tests/test_carretera.py`: arranca px68k, conduce, y exige
que el eje de la calzada **cerca** y el eje **lejos** se hayan movido distinto.
Comprobada fallando sin la interrupción: `0 not greater than 8 ... eso es un
scroll unico, no uno por linea`.

`docs/x68000.md` cuenta las dos medidas y la interrupción por tramo.

Y de paso, dos casillas de la tabla del README que llevaban mintiendo desde
1.38: el sonido de la Neo Geo ponía «YM2610 (SSG)» y el de la Mega Drive «PSG
SN76489» —las dos tocan **FM** desde entonces—, y el parallax del X68000 ponía
«no» cuando tiene una capa, la pantalla gráfica, que es justo la que ahora se
lleva la calzada.

## 1.44

**Quién tapa a quién en la calzada: ahora el mismo en las ocho máquinas.**

El orden del tráfico estaba escrito en la Mega Drive y en ninguna más. El
Amiga, el A1200, el CD32, el Atari ST y la Jaguar lo dibujaban en el orden de
la **lista de entidades**, así que cuando dos coches se solapaban tapaba el que
tocara —y no el mismo en cada máquina—, que es justo la regla que el kit se
impone en todo lo demás. El Amiga hasta lo llevaba escrito en un comentario que
el código no cumplía: *"se dibuja de más lejos a más cerca"*, y no lo hacía.

Ahora lo decide el motor, `np_carretera_trafico()`: proyecta cada cosa **una
vez**, se queda con las doce más cercanas y las devuelve **de lejos a cerca**.
Cada máquina se limita a recorrer la lista —de principio a fin las que dibujan
encima de lo ya dibujado, y del revés la Neo Geo, donde el que tapa es el
sprite de número más bajo—. La Mega Drive y la Neo Geo, que cada una tenía su
copia de la ordenación, se han quedado sin ella: cincuenta líneas menos y una
sola cuenta para las ocho.

Dos pruebas nuevas:

- una compila el motor en el ordenador, conduce 240 frames y exige que la lista
  venga ordenada y recortada al tope;
- y la que habría cazado el fallo: que **ninguna máquina se monte su propio
  orden**, mirando que las que dibujan carretera pidan la lista al motor y no
  se recorran las entidades por su cuenta.

Comprobadas fallando con el código de antes.

## 1.43

**El kit ya sabe leer un disco de sistema de Human68k 3.x.**

Buscando por que la carretera no se podia probar en el X68000 salio esto, que
es anterior y mas gordo: `tools/ngplat/x68k_disk.py` daba por supuesto **un
solo** formato de sector de arranque, el de Human68k 2.x —nombre de fabricante
de dieciseis bytes y el BPB detras, en big endian, a la 68000—. Los discos de
sistema de 3.x en adelante, los que arrancan con el IPL `X68IPL30`, usan el BPB
de MS-DOS tal cual: nombre de ocho bytes y todo en little endian.

Leyendo un 3.02 con la cuenta del 2.x salen numeros imposibles —sectores de 208
bytes, 254 FAT, 512 sectores reservados— y de ahi para abajo no se salva nada:
el directorio cae en cualquier sitio. Ahora se prueban los dos y se queda el
que describe un disquete que podria existir; si no cuadra ninguno, se avisa en
vez de seguir con basura.

Y una vez leido bien apareció el segundo detalle: ese disco llama al suyo
`Autoexec.Bat`, con mayusculas y minusculas. `reemplazar_archivo` comparaba los
nombres byte a byte, asi que no lo encontraba y no habia manera de dejar el
juego puesto para que arrancara solo. Human68k **guarda** el nombre como se lo
escribieron pero lo busca sin distinguirlas, como cualquier FAT; ahora el kit
hace lo mismo (`leer_archivo` ya lo hacia).

Tres pruebas nuevas en `tests/test_x68000.py`, las tres comprobadas fallando
con el codigo de antes: que el BPB se lee de las dos maneras y da lo mismo, que
un sector de arranque que no es ninguno de los dos avisa, y que el archivo se
encuentra aunque no cuadren las mayusculas.

**Lo que sigue sin estar**: la carretera en el X68000. El motivo es que hoy
**ningun** juego del kit llega a pantalla en px68k: Human68k carga, el juego
cambia al modo de pantalla de la ROM y se muere antes de escribir su
temporizado. No es de estos cambios —un binario de hace dos semanas falla
igual— y no es del disco: se ha comprobado que el archivo se escribe y se lee
identico, y que la FAT que escribe el kit coincide **byte a byte** con la que
escribio Sharp. Queda por encontrar.

## 1.42

**La carretera en la Neo Geo, y el escalador de sprites que ninguna otra
máquina tiene.**

La Neo Geo es la única de las ocho que no tiene **nada** con lo que deslizar
una imagen línea a línea: ni un plano que correr (la Mega Drive, el X68000), ni
un copper que lo cambie en mitad de la pantalla (el Amiga), ni una lista de
objetos por línea (la Jaguar). Aquí todo son sprites, y un sprite de Neo Geo es
**una columna**: justo lo contrario de lo que hace falta.

Así que la carretera va en **bandas**: la misma imagen que se lleva la Mega
Drive, repartida en filas de veintiuna columnas de sprite, una fila cada 16
líneas, y cada banda corrida lo que diga la proyección en su línea de en medio.
Son 294 de los 381 sprites de la consola; a los actores les quedan 48, que para
una calzada donde se ven dos coches de media sobran.

Y el tráfico usa **el escalador (SCB2)**, que es lo que más distingue a esta
placa y llevaba sin tocarse desde el principio. El motor elige el dibujo con
una función nueva, `np_carretera_dibujo_zoom()`, que es como la de las otras
siete pero al revés —no el dibujo más grande que valga, sino el más pequeño que
no se quede corto, para que un coche lejano siga costando un sprite y no
cuatro— y el hardware tapa el escalón hasta el tamaño exacto. Aquí los coches
no crecen a saltos de cinco tamaños: crecen.

**Y de paso, la proyección va tres veces más rápida en las ocho máquinas.**

Al medir el primer frame de carretera en el banco de Neo Geo salieron 400.000
ciclos, el doble de los 200.000 que da la consola. Lo que no cabía no eran los
sprites de las bandas —eso costaba 18.000—: era `np_carretera()`, la tabla de
la proyección, que hace **160 divisiones de 32 bits por frame**. En un 68000
una división de 32 bits no es una instrucción: es una llamada a una rutina de
la biblioteca, cientos de ciclos. Tres arreglos, y los tres dan exactamente los
mismos números que antes (no son aproximaciones, es no repetir trabajo):

- lo que encoge cada tramo **no cambia nunca** —su distancia es una constante—,
  así que sale de una tabla de 320 bytes que se llena la primera vez;
- de los ciento y pico tramos que caben en pantalla, casi todos ocupan **una
  sola línea**, y ahí no hay nada que repartir: el `dcx` que se calculaba no lo
  usaba nadie. Quedan unas veinte divisiones;
- y la multiplicación de la proyección se hace de 16 por 16, que en el 68000 es
  un `muls.w` y no otra llamada a la biblioteca. Los dos números caben de sobra.

De 400.000 a 187.000 ciclos de media. Lo aprovechan las ocho: la Mega Drive es
más lenta todavía que la Neo Geo y pagaba lo mismo.

El banco de pruebas del kit ha aprendido el zoom (`tests/maquina_neogeo.py`,
`_sprite_encogido`), que era lo único grande que le faltaba a su chip de vídeo.
Del escalador modela el tamaño; qué píxel exacto se queda lo decide en el chip
de verdad una tabla suya, y eso sigue sin poder comprobarse fuera de una placa.

Pruebas nuevas: que la calzada se ve y **se mueve con el trazado** (siguiendo
el eje del asfalto en una fila de cerca y otra de lejos: las dos se mueven, y
la de cerca barre mucho más, que es lo que hace la perspectiva), que el
escalador se usa de verdad y con un valor distinto por coche, y que el frame
cabe en los ciclos de la consola.

Sigue sin estar: el X68000 todavía no dibuja la carretera.

## 1.41

**La carretera en la Jaguar: de un frame de cada tres a todos.**

La Jaguar sí dibujaba la carretera; lo que pasaba es que casi nunca se veía. El
Object Processor **gasta** la lista de objetos según la dibuja —le va restando
de la altura y sumando a la dirección—, así que el retrazo que pasaba mientras
el juego pensaba se encontraba una lista consumida y dejaba la pantalla en
negro. Contando frames en Virtual Jaguar salían dos de cada tres en negro, y
desde fuera parecía que la carretera no se dibujaba en absoluto.

Tres cosas, por orden de lo que dio cada una:

**Las líneas que se corren lo mismo van juntas.** La carretera eran 224
objetos, uno por línea. La curva hace que muchas líneas seguidas tengan el
mismo desplazamiento, y un objeto puede tener varias líneas de alto: juntando
tramos se baja a unas pocas decenas. Del 33% al 50%.

**Y la vuelca la interrupción de vídeo.** Volcar más veces desde el bucle tapa
retrazos —66% con dos, 75% con tres—, pero nunca el último: el que pasa
**mientras el juego piensa**, que por definición es cuando el bucle no está
mirando. Con la interrupción se ve el **100%**, y además el juego va más
deprisa, porque ya no gasta dos retrazos esperando a nada.

Encenderla tuvo su ración de sorpresas, todas medidas en el emulador:

- **TOM no interrumpe por autovector.** Pone su propio número de vector, el 64,
  que en el 68000 es `$100`. Sólo ahí: se ve el 100%. Sólo en el autovector de
  nivel 2 (`$68`): la máquina se va a paseo y no se ve nada.
- **La lista que vuelca la interrupción no puede ser la que escribe el juego**
  —la pillaría sin el `STOP` del final y el chip se saldría de la lista—, así
  que hay una tercera copia, la maestra, que se llena de una pieza.
- **Y esperar el retrazo mirando el contador de línea deja de valer.** Entre la
  línea en la que interrumpe y el final de la cuenta hay diecisiete medias
  líneas y volcar tarda más: el bucle nunca llegaba a ver el contador pasado y
  se quedaba dando vueltas. La imagen se veía entera **y quieta** —el 100% de
  los frames con la misma foto, con el crono parado—. Ahora el bucle espera una
  bandera que pone la rutina.

El aviso, para quien venga detrás: *se ve entero* y *el juego avanza* son dos
cosas distintas, y una prueba que sólo cuente colores no distingue una de otra.

Sigue sin estar: la Neo Geo y el X68000 todavía no dibujan la carretera.

## 1.40

**La carretera en el A1200 y en el CD32: de no compilar a caer en el mismo
píxel que en el A500.**

Tres fallos encadenados, y ninguno avisaba.

**No compilaba.** `np_amiga.h` declaraba los tonos de la calzada de 32 bits
cuando la máquina es AGA, y el compilador los emitía de 16 siempre —a
propósito: un color de 24 bits se escribe en dos veces, con `BPLCON3` en medio,
y eso serían diez escrituras de copper por línea en vez de cuatro—. El género
de conducir no llegaba a enlazar para ninguna de las dos máquinas, así que
nadie lo había visto por dentro.

**El cielo salía verde.** En AGA un color son veinticuatro bits y se escribe en
dos veces, los cuatro de arriba de cada canal y luego los de abajo con `LOCT`.
La rama de carretera lo escribía de una sola vez. Y debajo había otra: el color
de fondo de un nivel (`NpLevel.background`) era de dieciséis bits, que cabía
justo en las siete primeras máquinas, y en AGA se truncaba sin decir nada.
Ahora son treinta y dos.

**Y la calzada se quedaba 16 píxeles a la izquierda, siempre.** Ésta costó, y
la explicación es bonita: el A1200 y el CD32 leen los bitplanes **de 32 en 32
bits**, que es lo que permite ocho bitplanes. El puntero de un plano no se
mueve píxel a píxel: salta lo que el chip lee de una vez, y lo que falta lo
pone el scroll fino. Con lecturas de 32, el salto es de 32 píxeles, pero **el
margen para retrasar el plano sigue siendo de 16**: la DMA empieza ocho relojes
antes y ahí no cabe más. Medido en el emulador: sumarle 16 al scroll fino no
mueve ni un píxel. De las 32 posiciones posibles sólo salían la mitad.

El marcador, que va en el otro plano, caía en su sitio; la calzada no. Adelantar
`DDFSTRT` un bloque deja sitio para 32 y descuadra la ventana de pantalla
entera —probado—. Así que conduciendo, AGA lee de 16 en 16 como el A500: el
salto y el margen vuelven a cuadrar. Aquí el ancho de banda sobra, que son
cuatro bitplanes por plano y no ocho. Fuera de la carretera AGA sigue leyendo
de 32 en 32.

Hay prueba nueva que lo vigila: arranca el mismo circuito en un A500 y en un
A1200 emulados —en dos procesos, que PUAE no se deja arrancar dos veces— y
exige que la calzada empiece y acabe en el mismo píxel en cinco líneas de
pantalla. Devolviendo AGA a las lecturas de 32 falla, con los 32 píxeles de
diferencia delante.

Lo que sigue sin estar: la Jaguar no dibuja la carretera en absoluto —tampoco
lo hacía antes—, y la Neo Geo y el X68000 todavía no la dibujan.

## 1.39

**El tráfico de la carretera, en perspectiva. Antes no se veía ni un coche.**

El género de conducir compilaba, se jugaba y la calzada se veía perfecta —el
horizonte, los arcenes, las rayas corriendo, el coche en su sitio—. Lo que no
salía era el tráfico: en la vista de carretera las ocho máquinas seguían
dibujando los actores con la cámara del mapa, que en este género es el trazado
y no lo que se ve, así que los coches caían fuera de la pantalla. El motor ya
sabía dónde van (`np_carretera_donde`) y el preview los pintaba; las máquinas
no.

**Cinco tamaños, no un escalador.** De las ocho, sólo la Neo Geo sabe encoger
un sprite por hardware. Así que el compilador saca del mismo PNG cinco versiones
ya reducidas de cada cosa que puede salir en la calzada, y el motor elige la que
toca (`np_carretera_dibujo`, compartida para que las ocho elijan igual).

Cuántos tamaños y cuáles está **medido, no elegido**: conduciendo el circuito
del andamiaje con el piloto de `tests/pilotar.js`, el tráfico se ve 5.142 veces
y la mitad de ellas **por debajo de la escala 32** —un octavo de su tamaño—. Los
grandes casi no se usan y los pequeños son casi todo, así que hay más tamaños
cerca del final: 256, 128, 64, 32 y 16 de 256.

**Al encoger no se promedia, se vota.** Estas máquinas tienen dieciséis colores:
un color nuevo es un color que no cabe. Cada píxel del resultado se queda con el
que más se repite en el cuadrado que le toca, y eso además salva la silueta: un
coche de 64 × 32 reducido a 8 × 4 tomando el píxel del medio se queda en cuatro
píxeles de carrocería o en nada según dónde caiga la rejilla, y parpadea al
alejarse.

**Y un detalle que costó una tarde.** Esos dibujos encogidos no traen ni un
color nuevo, pero si se cuentan al **repartir color** sus píxeles pesan, y en
una máquina corta de color eso cambia qué colores sobreviven. En el Amiga le
cambió la paleta al coche del jugador y el coche desapareció, pintado con los
grises del asfalto, sin que nada avisara.

Dónde está comprobado, arrancando la ROM o el disquete de verdad:

| | |
|---|---|
| Mega Drive | se ve, con prueba automática en el emulador |
| Amiga (A500) | se ve |
| Atari ST | se ve |
| A1200 y CD32 | **ahora compila** (no compilaba: `np_amiga.h` declaraba los tonos de la calzada de 32 bits y el compilador los emitía de 16) y los registros de color ya siguen a la máquina (dieciséis por plano en AGA, ocho en OCS, estaba fijo en ocho). El coche y el tráfico salen bien; el asfalto todavía sale con los colores cambiados |
| Jaguar | el código está puesto, pero **esa máquina no dibuja la carretera en absoluto** y tampoco lo hacía antes |
| Neo Geo y X68000 | todavía no dibujan la carretera |

La prueba nueva no mira registros: conduce, busca en la pantalla los colores que
sólo tiene el tráfico y exige que **lo de abajo se vea más ancho que lo de
arriba**. Contar el total no valía —se probó—: el tráfico va a tu velocidad y el
total se queda casi clavado aunque la perspectiva esté bien.

**Y una que costó y conviene recordar.** En el Atari ST, refactorizar el pintor
de actores para que el tamaño viniera por parámetro —una función, limpia, con
`np_pintar_actor` llamándola— hizo que un juego **normal** pasara de tocar 16
notas de 16 a tocar 8. De las ocho máquinas ésa es la más justa de ciclos y lo
que se pierde en el frame se oye en la melodía; ni `inline` lo salvaba. Ahora
hay dos pintores casi iguales, el segundo detrás de un `#if`, y en un juego que
no sea de conducir el camino de siempre queda exactamente como estaba.

## 1.38

**Música de FM de verdad en las tres máquinas que tienen el chip, y con el
timbre escrito en el `game.yaml`.**

Hasta ahora la Mega Drive, la Neo Geo y el X68000 tocaban la música con lo
mismo que las demás: ondas cuadradas. Las tres llevan un chip de FM de cuatro
operadores de Yamaha, y los tres son primos —el YM2612, el YM2610 y el
YM2151—, así que no hacía falta escribir tres cosas sino una.

**Un timbre, tres chips.** Un timbre de FM son cuatro osciladores de seno con
su envolvente y una de las ocho maneras de conectarlos entre sí. Los tres chips
guardan por operador **los mismos seis números con la misma forma**, y hasta en
el mismo orden raro (1, 3, 2, 4): lo único que cambia es dónde se escriben y
cada cuánto —en la familia OPN los operadores van de cuatro en cuatro, en la
OPM de ocho en ocho—. Así que el kit emite los mismos bytes para los tres y
cada driver los mete en sus registros. Hay una prueba que lo vigila: si algún
día dejaran de coincidir, avisa.

En el `game.yaml` todo eso es una palabra por pista:

```yaml
    bosque:
      velocidad: 8
      timbres: [flauta, bajo]
      pistas:
        - "do4 mi4 sol4 mi4 | fa4 la4 do5 la4"
        - "do3 -  do3 -     | fa3 -  fa3 -   "
```

Los ocho que trae el kit: `cuadrada` (el de siempre, y el que sale si no dices
nada), `organo`, `flauta`, `bajo`, `metal`, `campana`, `cuerda` y `pizzicato`.
Todos los juegos que crea `ngplat nuevo` vienen ya con los suyos puestos.

**Se puede oír sin compilar.** El preview no sabe hacer FM, pero sabe tocar una
onda dada por sus armónicos, y la onda de un timbre con multiplicadores enteros
—que son todos los del kit— repite exactamente cada ciclo de la nota. Así que
el compilador calcula los armónicos de los ocho y el navegador los toca: se
elige el timbre en el editor y se oye lo que va a sonar.

**La Neo Geo, que es la que más camino tenía.** Ahí el chip no cuelga del
68000: lo maneja un Z80 con su propia ROM, que también escribe el kit. Ahora
esa ROM carga el timbre de cada pista al empezar la canción —veintitantos
registros, una sola vez, con el volumen ya dentro— y cada nota le cuesta cuatro
escrituras: soltar, los dos bytes de la nota y volver a pulsar. Dos cosas que
no avisan cuando se hacen mal y costaron lo suyo:

- **Los canales de FM de este chip empiezan en el 1, no en el 0.** El YM2610 es
  un YM2608 al que le quitaron el primero de cada tres. Escribir el canal 0 no
  da error: no suena y ya.
- **El chip se queda ocupado detrás de cada escritura y no lo dice.** Detrás
  del dato de un registro de FM son unos 83 ciclos de su reloj, diez
  microsegundos a 8 MHz. El driver los espera contando `nop`.

Medido en el banco de pruebas del kit: **16 de 16 notas** de la melodía del
`game.yaml` y el efecto de salto 4,8 veces por encima del fondo, con el frame
más caro en 198.756 ciclos de los 200.000 que da la consola.

**Lo que falta.** El Amiga, el CD32, la Jaguar y el Atari ST leen `timbres:` y
lo ignoran: tocan las mismas notas con la onda que tienen. Y el X68000 está
comprobado compilando, no oyéndolo: para arrancarlo hace falta un disquete de
Human68k con unos 150 KB libres, y el que hay no llega.

## 1.37

**Dos mecánicas nuevas para el género de plataformas, las dos de Pitfall: los
cocodrilos y la liana de balanceo.**

**El cocodrilo** no se mata: se le coge el momento. No se mueve de su sitio y
lo único que hace es abrir y cerrar la boca, y **con la boca cerrada es
suelo**: se le pisa el lomo y se cruza por encima. Con la boca abierta, muerde.
Entre una cosa y otra hay doce frames de aviso en los que entreabre y se le ven
los dientes, porque sin aviso esto no es un puzle sino una trampa. Puestos
varios seguidos abren **en ola** —cada uno arranca el ciclo un tercio después
que su vecino, y el desfase sale de la columna del mapa en la que está— así que
una charca de tres se cruza al paso y no corriendo.

**La liana** es la otra mitad. Cuelga de donde la pongas, se balancea sola y se
coge **en el aire y de un roce**: no hay botón de agarrar, la liana se coge
saltando bien. Colgado no se anda ni se cae —te lleva ella— y lo único que se
decide es cuándo soltarse: con salto sales con lo que llevara la punta, con
abajo te dejas caer a plomo.

**Dónde no están: en el juego que crea `ngplat nuevo`.** Y conviene decirlo con
los números delante, porque es el tipo de cosa que se descubre tarde. Ese juego
tiene que arrancar y correr a 50 imágenes por segundo en un **Amiga 500 de 512
KB**, y ahí ya no queda sitio:

- Con la liana puesta, el ejecutable pasa de 66 KB a 82 y, con los 120 KB de
  BSS, el juego pide 202 KB de RAM chip cuando en un A500 caben unos 190: **el
  disquete no arranca**, se queda el escritorio del sistema en pantalla y sin
  un mensaje. La culpa es del dibujo: la liana dibuja la cuerda entera y son 45
  casillas de gráficos, la mitad de todo lo que gasta el juego (con el primer
  dibujo, de 80x64, eran 99 KB). Medido también al revés: el mismo disquete
  **sí** arranca si a la máquina emulada se le pone un mega de RAM chip.
- Con el cocodrilo puesto sí arranca, pero el juego baja a **25 imágenes por
  segundo**. Se cazó por la música, que sonaba a la mitad de velocidad: el
  analizador oía cada nota dos veces seguidas.

Así que se quedan fuera del juego de partida y dentro del kit: motor, preview,
editor, dibujos (`graficos/cocodrilo.png` y `graficos/liana.png` se crean con
cada proyecto nuevo) y el bloque listo para pegar en `docs/formato.md`.

**Y de paso, tres arreglos del motor que valen para todos:**

- **La liana no se balanceaba sola.** Colgaba a plomo con velocidad cero, y un
  péndulo parado en el punto de abajo se queda ahí para siempre. Ahora empieza
  tumbado del todo hacia un lado, y `amplitud` —que en una liana son **grados**,
  no píxeles— dice cuánto.
- **Y se paraba a media partida.** La fuerza que tira del péndulo es su propio
  seno partido por 256, y en números enteros eso vale **cero** para cualquier
  ángulo por debajo de diez grados: la liana se frenaba, entraba en esa zona
  muerta y se quedaba tumbada y quieta. La velocidad se guarda ahora dieciséis
  veces más fina, y las dos cuentas son divisiones y no desplazamientos: un
  `>>` de un número negativo redondea hacia abajo y no hacia cero, y esa
  diferencia de medio bit, sesenta veces por segundo, le daba cuerda por un lado
  y se la quitaba por el otro.
- **Soltarse no servía de nada.** Uno se soltaba en la punta y en el frame
  siguiente seguía a un palmo de ella, así que se volvía a enganchar. Ahora hay
  veinte frames sin poder agarrarse a nada.

**El bot sabe usarlas**, que es lo que hace que el botón «¿se puede terminar?»
siga diciendo la verdad: ni el cocodrilo ni la liana son bichos a los que pegar,
un agujero con liana no se salta sino que se espera en el borde a que la punta
venga hacia acá, y **no se suelta en el extremo** —ahí la punta está quieta y se
cae a plomo dentro del agujero— sino a medio subir por el otro lado.

**Y un byte que costaba 2000 ciclos.** El estado de la liana empezo siendo dos
campos en la estructura del jugador —de cual cuelgas y los frames que quedan
sin poder agarrarte— y con eso la Neo Geo se salia del frame: 200758 ciclos de
los 200000 que da, en un juego **sin una sola liana**. La estructura pasaba de
72 bytes a 74, gcc cambiaba de estrategia y lo pagaba el juego entero. Se
comprobó que no era cosa de la liana: con dos bytes de relleno que no lee nadie
sale el mismo número. Ahora las dos cosas van en **un byte con signo** —positivo
la liana de la que cuelgas, negativo lo que queda de espera; nunca pasan a la
vez— que cabe en el hueco que la estructura ya tenía. Vuelve a 198746, que es
lo que costaba antes de tocar nada.

**El compilador avisa cuando un juego no cabe en un A500.** Todo lo que hace un
juego de Amiga —código, datos y BSS— lo reserva AmigaDOS en RAM chip, y en una
máquina de 512 KB lo que queda libre son unos 190 KB. Pasado eso el disquete
arranca, el sistema no puede cargar el juego y en la pantalla se queda el
escritorio: ni un mensaje. Ahora sale un aviso con los KB que ocupa y los que
caben.

**Un alias que faltaba:** `alcance:` no era ninguno de los nombres de la opción
`rango` de un enemigo, así que la cuerda de una liana medía los 96 píxeles de
serie en vez de los que pidiera el ejemplo. Ahora `largo:` y `cuerda:` valen
también.

## 1.36

**Un juego de conducir ya compila para el X68000.** No compilaba: reventaba con
un `ValueError` en el generador de código. El X68000 se lleva sus capas a la
pantalla gráfica y **vacía** `build.layers`, así que la capa de la carretera se
quedaba huérfana y `build.layers.index(build.asfalto)` no la encontraba. No era
un error: era que esa máquina no la dibuja desde ahí. Ahora se dice `-1` y el
que la dibuje sabrá de dónde sacarla.

Iba camuflado desde que existe el género: la comprobación de que «las ocho
compilan» buscaba líneas que empezaran por `error`, y una excepción de Python
no empieza por `error`. Ahora se mira el código de salida.

**Y los registros del MFP, apuntados.** El X68000 no tiene tabla de líneas
—tiene un solo registro de scroll para la pantalla gráfica— pero el CRTC sabe
avisar cuando el haz llega a la línea que diga `R09`, y ese aviso entra en el
MFP por GPIP6. Cambiar el scroll 224 veces por frame desde esa interrupción es
lo único que hace que la carretera quepa ahí: pintarla no cabe, porque su
pantalla gráfica gasta **una palabra por píxel** y son 36.000 escrituras
largas, tres veces el presupuesto de un frame. Los registros quedan puestos y
documentados; la interrupción todavía no se levanta.

**Lo que bloquea comprobarlo**, y conviene decirlo con nombre: el disquete de
Human68k con el que se prueba el X68000 tiene **76 KB libres** y un juego de
conducir ocupa 137. Se intentó rehacer un disco de arranque con lo justo:
arranca Human68k, pero sin `\SYS\` el juego ya no llega a ejecutarse. Hasta
que haya un disco con sitio, el X68000 no se puede comprobar de verdad, y sin
comprobarlo no se escribe código de interrupciones.

## 1.35

**Dos maquinas mas dibujan la carretera: el Atari ST y la Jaguar.** Van cuatro
de ocho —Mega Drive, Amiga (con el A1200 y el CD32), Atari ST y Jaguar— y cada
una la hace de una manera distinta, que es justo lo que hace interesante el
problema.

**El Atari ST no desliza nada: pinta.** No tiene scroll de ninguna clase —ni
planos, ni copper, ni tabla de líneas—, así que la carretera se dibuja entera
en cada frame. Y sale barato, que es lo sorprendente: una línea de carretera
son cinco trozos de un color más la raya del medio, y un trozo de un color en
un ST son palabras iguales. Dibujar la carretera entera cuesta **menos** que
mover el escenario de un juego de plataformas, que es lo que obliga al ST a
refrescar a 25 y a un juego de conducir no.

**La Jaguar lo tiene de serie.** El Object Processor recorre la lista de
objetos en **cada línea de barrido**, así que un mapa de bits de una línea de
alto con su propia X **es** una entrada de scroll por línea. Doscientas
veinticuatro de ésas y la carretera está puesta. Por lo demás va como la Mega
Drive: la misma imagen con las cuatro franjas dentro, y las rayas corren
rotando la tabla de colores.

**Una tercera forma de pedir la carretera.** El ST no necesita la imagen: la
pinta él. Sólo necesita los siete colores, para pedirlos por su número. Así que
`Sistema.carretera_como` tiene ahora un tercer valor, `"muestra"`: un cuadro de
16×16 con los siete tonos, que ocupa un dibujo y no dos mil.

**Y la cuenta de los bordes, escrita una sola vez.** `np_carretera_bordes` da,
para una línea de pantalla, las cuatro columnas donde empieza y acaba cada cosa
—hierba, arcén, calzada, arcén, hierba— y si ahí toca raya. Es la misma cuenta
con la que el compilador dibujó las texturas de la Mega Drive y del Amiga, y
está en el motor para que las ocho máquinas saquen el mismo píxel. La usan el
ST y, cuando les toque, el X68000 y la Neo Geo.

De paso, la Jaguar ya no rechaza un circuito por alto —eso entró en la 1.33 y
ahora se usa de verdad—.

**Lo que falta:** el X68000 y la Neo Geo. Las dos piden trabajo de verdad, y
por razones opuestas. El X68000 tiene un píxel por palabra en su pantalla
gráfica: pintar 224 líneas no cabe en un frame (medido: unos 36.000 escrituras
largas, tres veces el presupuesto), así que necesita **scroll por línea**, y
para eso hay que despertar la interrupción de rástere del CRTC, que el kit
todavía no toca. La Neo Geo no tiene memoria de pantalla en absoluto: sólo
sprites, y ahí la carretera hay que componerla con tiras encogidas.

## 1.34

**Los coches del Amiga sí salían.** La 1.33 decía que en el Amiga se veía la
carretera pero no los coches encima. No era verdad: se dibujan bien. Lo que
pasaba es que el coche **parpadea** mientras el jugador es invulnerable
—`np_player_visible` lo apaga cada dos frames, igual que en las ocho máquinas—
y en esa vuelta sin volante el coche se estrellaba contra el arcén sin parar.
Medido ahora: sale en 10 de 20 frames en el Amiga y en 20 de 20 en la Mega
Drive, donde en esa misma prueba no llegaba a chocar. Corregidas la nota del
código, la de `docs/amiga.md` y la del CAMBIOS.

Vale la pena decir cómo se cerró, porque el error fue de método: al buscar el
coche en la captura estaba mirando dos filas de píxeles por encima de donde
cae, y con eso «no está» y «está y parpadea» se parecen mucho. Se acabó
imprimiendo `cx` y `cy` **en el propio marcador del juego** con
`np_hud_number`, que es la manera más corta que hay de que una máquina de 1985
te diga lo que está pensando.

**Y un tope en el borde de la calzada.** El desplazamiento de la imagen se
queda ahora a una casilla de los extremos en vez de pegarse a ellos. Queda
anotado el escaloncito que sigue viéndose en las curvas más cerradas —el
scroll fino retrasa el plano y esos píxeles no se han leído— y cuál es su
arreglo de verdad: leer una palabra de más por línea. No se hace de paso
porque toca los dos planos y todos los géneros.

## 1.33

**El Amiga dibuja la carretera** —y con ella el A1200 y el CD32, que llevan el
mismo dibujante—. Es la segunda de las ocho, y la que obliga a plantear el
género de otra manera, porque el Amiga no puede hacer lo que hace la Mega
Drive… y a cambio puede hacer algo mejor.

**Dos maneras de que las franjas corran, y cada máquina usa la suya.** La Mega
Drive se lleva la calzada con las cuatro franjas **dibujadas dentro** —cuatro
colores por cosa— y rota la paleta. Eso son doce huecos de paleta, y un plano
del doble plano del Amiga OCS tiene siete: no cabe. Pero el copper del Amiga
puede cambiar de color **en mitad de la pantalla**, así que allí la carretera
va **lisa** —un color por cosa: hierba, arcén, calzada y raya— y las bandas las
pinta el haz, línea a línea. Sale más barato *y* cabe. Lo elige cada sistema
con `Sistema.carretera_lisa`, y el compilador dibuja una textura u otra.

**El motor da la tabla que hace falta.** `np_carretera_medio[]` y
`np_carretera_banda[]`: por cada línea de pantalla, lo ancha que se ve la
calzada y a qué franja pertenece. No depende de la cámara, así que se calcula
una vez al cargar el nivel. Es la misma cuenta que hace el compilador para
dibujar la textura y la que hace el preview.

**Y el doble plano, que es lo que lo hace posible.** La carretera va en el
plano de atrás y los coches en el de delante. Si compartieran plano el coche
saldría a escalones —una tajada por cada línea con su desplazamiento—, que es
justo lo que la Mega Drive evita usando sprites.

Por frame: por cada línea de pantalla con carretera, una espera del copper y
seis escrituras —el módulo (cuánto se corre la imagen de una línea a la
siguiente), el scroll fino y cuatro colores—. Ni un píxel que dibujar.

**Un fallo viejo que salió por el camino.** El doble plano del Amiga tenía la
lista del copper mal medida: la sección del juego escribe dos pares de
registros y `NP_COP_JUEGO_PTR` daba tres por hechos, así que `np_punteros`
escribía dos palabras corridas y, de la línea del marcador para abajo, el
copper se ponía a escribir registros que no tocaban —colores incluidos—.
Afectaba a **cualquier** juego en `amiga: 8colores`, no solo a los de conducir.

**Y el mapa de bits, a medida.** Un juego de conducir se lleva ahora una
ventana de 512 × 256, que es lo que mide la carretera: los dos planos ocupan
96 KB de RAM chip en vez de los 132 de la ventana ancha. En un A500 eso es la
diferencia entre arrancar y no arrancar —medido: con la ventana ancha, AROS
contesta «file is not executable» y se queda en el shell—.

**Lo que todavía no está:** en el Amiga la carretera se ve, pero **los coches
encima no**. Están pintados en el plano de delante y ese plano no sale en la
zona del juego, aunque el marcador —que es el mismo plano con otro puntero— sí.
Descartado que sea dónde cae el coche o la comprobación de visibilidad:
forzándolo a un píxel fijo tampoco aparece. Está anotado en `np_video.c`.

También: la Jaguar ya no rechaza un circuito por alto, igual que ya hacían la
Mega Drive y el Amiga. Conduciendo, el mapa es el trazado y no lo que se ve.

## 1.32

**La Mega Drive dibuja la carretera.** La primera de las ocho, y la que marca
el camino: la calzada en perspectiva la trae hecha el compilador como una capa
normal —512×224, 74 tiles distintos—, se pinta **una sola vez** en el plano B
al empezar el nivel, y en cada frame lo único que se escribe son las 224
entradas de la tabla de scroll horizontal, una por línea de pantalla. Ni un
tile que rehacer. El VDP trae el scroll por línea de serie (registro 0x0B a 3)
y la tabla cabe justa en el hueco de 0xAC00, antes de la ventana.

Que la calzada mida **siempre lo mismo de ancho** es lo que abre las ocho
máquinas: si el ancho no cambia, lo que se ve en cada línea es siempre la misma
imagen y sólo cambia por dónde pasa. Deslizar una imagen por línea lo hace el
hardware de las ocho —scroll por línea en Mega Drive y X68000, el copper en
Amiga y CD32, la lista de objetos en la Jaguar—.

**Y las rayas que corren hacia ti no se dibujan: se rotan.** Son cuatro huecos
de paleta por cada cosa —calzada, arcén, hierba— y se rotan un paso por frame.
Van en parejas, **A, A, B, B** y no A, B, A, B: alternando, rotar un paso sólo
intercambia dos colores y las bandas **parpadean**; en parejas, cada rotación
mueve la frontera un tramo, y entonces corren. Todo el efecto de velocidad sale
de cómo se ordenan cuatro números.

**El fallo que costó una tarde, y lo que se ha hecho para que no vuelva.** La
rotación estaba bien desde el primer día y la carretera salía **lisa**. La Mega
Drive guarda **tres bits por canal** —ocho niveles— y los dos grises del asfalto
que traía el kit, `#4a4a52` y `#42424a`, se llevan ocho puntos: le caen en el
**mismo gris**. La paleta rotaba, sí, rotaba cuatro colores idénticos. Desde
fuera parecía exactamente lo mismo que si las escrituras a la CRAM no llegaran.

Tres cambios, y los tres valen para las ocho máquinas:

- los dos tonos de cada pareja van ahora **un escalón de tres bits entero**
  (255/7 ≈ 36 puntos), que es lo que aguanta la máquina más corta de color del
  kit —la Mega Drive y el Atari ST—;
- el compilador **avisa** si el `carretera:` de un `game.yaml` elige dos tonos
  que se funden en la máquina de destino, y dice cuál y cuántos bits tiene esa
  máquina (`Sistema.avisos_de_carretera`);
- el punto de azul que separa las cuatro entradas de paleta —hace falta, o el
  cuantizador las junta en una y no queda nada que rotar— se **ancla** dentro
  de un escalón: antes podía caer justo en una frontera y aparecer como una
  raya que no tenía que estar.

Y una prueba nueva que mira las ocho máquinas, y otra que comprueba que el
aviso salta.

## 1.31

**El decimo genero: la carretera.** Un juego de conducir de los recreativos: la
carretera se va hacia el horizonte y lo unico que se hace es correr sin
salirse.

Por dentro **no es una vista nueva**. Es la cenital de siempre: el mapa es el
trazado de la carretera visto desde arriba y el coche lo sube de abajo arriba.
Lo que cambia es que no se anda, se **acelera**.

Y por eso la curva no hay que inventarla. El coche va **recto por el mapa**; si
la carretera tuerce y no giras, te sales. Para seguir una curva hay que moverse
de lado tanto como tuerza la carretera **por frame**, y como a mas velocidad
recorres mas carretera por frame, a punta hace falta mas volante del que hay.
Medido: una curva de 0.47 de pendiente pide 2.83 pixeles de volante a 6.0
px/frame -y solo hay 2.2-, pero a 3.5 pide 1.65 y se pasa. Ahi esta el genero
entero, y no esta programado en ningun sitio.

**El coche.** Dos marchas -la corta empuja y se queda corta, la larga arranca
despacio y es la que corre-, acelerador, freno, roce, un volante que manda
tanto mas cuanto mas corres, y el trompo. Cabe en el mando de las ocho
maquinas sin inventarse nada: accion acelera, abajo frena, saltar cambia de
marcha y la cruceta es el volante.

**La perspectiva.** `np_carretera()` rellena una tabla de 224 entradas, una por
linea de pantalla: por donde pasa el eje de la calzada, cuanto mide de ancho
ahi y que franja toca. Eso es **todo** lo que necesita una maquina, y es a
proposito: la Mega Drive y el X68000 la pintaran con su scroll por linea, el
Amiga y el CD32 con el copper, la Neo Geo con sprites encogidos, la Jaguar con
el blitter y el Atari ST a mano. La misma tabla, asi que la carretera cae en el
mismo pixel en las ocho. El preview hace la misma cuenta.

**El juego.** Trafico que adelantar -coches que van a lo suyo, por su carril, y
lo que decides es por que lado pasarlos-, el trompo al chocar (que no quita
vida: quita **tiempo**), y controles de paso que regalan segundos, que es la
unica moneda que hay.

**Una casilla nueva que no es del genero:** `lento` (hierba, arena, barro,
arcen). No para, **frena**. Vale igual para un charco en un juego cenital.

**Y una leccion que costo encontrar.** La primera version llamaba a la funcion
que mueve el trafico desde el bucle de enemigos, que es donde tocaba. Con eso
la Neo Geo pasaba de 198744 a 200660 ciclos por frame -y solo da 200000-, **con
o sin trafico en el juego**: gcc mete la funcion dentro, esa funcion crece,
necesita mas registros y se encarecen todos los bichos de todos los generos. Se
probo a moverla de sitio dos veces y el coste la seguia: lo caro no era
ejecutarla, era que la llamada estuviera ahi. Ahora se **borra al compilar**
con `NP_VISTA_CARRETERA`, igual que el kit ya hacia con la vista de cinta, y
los otros nueve generos no pagan un ciclo.

**Lo que todavia no esta:** las ocho maquinas **no dibujan la carretera**. El
motor la calcula y el preview la pinta, pero los ocho dibujantes siguen
pintando el mapa, que en este genero es el trazado y no lo que se ve. Un juego
de carretera compila y se juega igual, y el compilador **lo dice** al
compilarlo. En el navegador -`ngplat probar`- se ve como tiene que verse.

## 1.30

**Octava maquina: el Amiga CD32.** Por dentro no es una maquina nueva -es un
A1200 sin teclado y con lector de CD: mismo 68EC020, mismo AGA, mismos 2 MB de
RAM chip- y eso es justo lo que la hace barata y honesta: `--sistema cd32`
produce **el mismo ejecutable byte a byte** que el disquete del A1200, y hay
una prueba que lo comprueba. Lo que cambia es el envase.

**El CD.** `iso.py` monta un ISO 9660 sin depender de ninguna herramienta
instalada, igual que `adf.py` monta un disquete. Dentro va lo mismo que en el
disquete -el ejecutable y un `S/Startup-Sequence` que lo llama-, porque la
Kickstart del CD32 monta el CD como `CD0:` y lo arranca como si fuera un disco.

Lo que le dice a la consola que ese disco es suyo son dos campos del descriptor
principal: el identificador de sistema (`CDTV`, que usan los dos) y, en la zona
de uso de la aplicacion, la entrada **`TM`**: doce bytes en big endian que
apuntan al fichero de marca. El disco sale con la misma forma que usaba ISOCD
-la herramienta con la que se hicieron los CD32 de verdad-, escrita aqui desde
cero, y 21 pruebas nuevas la releen con la norma en la mano.

**La marca (`CD32.TM`) la pone quien compila.** Son 2048 bytes de Commodore y
sin ellos una consola de verdad no arranca el disco. No se pueden repartir con
el kit, igual que no se puede repartir una Kickstart:

```bash
make MARCA=/donde/lo/tengas/CD32.TM     # o dejalo al lado del Makefile
```

Sin marca el ISO se genera igual y es un CD valido y legible, pero no arranca
solo **y el compilador lo dice**. Antes de meterla se comprueba que mide 2048
bytes y que su huella SHA-1 es la que tiene que ser: un archivo equivocado da
un error claro en vez de un CD mudo.

**El mando no pide nada.** Un pad de CD32 enchufado al puerto se lee como un
joystick de dos botones -el rojo en la linea del disparo de siempre y el azul
en la del segundo boton-, que es exactamente lo que ya leia `engine/amiga`:
rojo salta y empieza la partida, azul ataca. Los otros cinco botones piden un
protocolo de registro de desplazamiento y no hacen falta, porque ninguno de los
nueve generos usa mas de dos.

Y como siempre, el CD32 entra en las mismas comprobaciones que las demas
maquinas: colores, niveles altos, limites y el juego de cada genero.

## 1.29

**El noveno genero: la aventura grafica.** Se senala, no se anda. El jugador
deja de ser un heroe y pasa a ser **un cursor**: no pesa, no choca, no cobra y
no puede morir. Se mueve por la pantalla con la cruceta, se elige un verbo con
un boton y se aplica a lo que senalas con el otro. Es la primera vista del kit
en la que **el mando lleva un estado**: lo que pasa al pulsar depende del verbo
que tengas puesto, y por eso mirar una puerta y abrirla son dos cosas
distintas sobre la misma casilla.

**Cuatro verbos: `mirar`, `coger`, `usar` y `hablar`.** Cuatro y no doce: con
doce, la mitad no se usa nunca y el juego se convierte en probarlos todos, que
es lo que mato al genero. Se llaman como tu quieras (`juego: verbos: [MIRAR,
COGER, USAR, HABLAR]`), salen escritos en el marcador delante de lo que llevas
encima, y el boton de saltar -que aqui no tiene nada que saltar- pasa al
siguiente en bucle.

**Las casillas contestan.** Cada simbolo de la leyenda puede llevar un guion
por verbo:

```yaml
'K': {tile: 20, tipo: vacio, debajo: 'u', mirar: mirar_llave, coger: coger_llave}
```

Y cuando la casilla senalada no dice nada contesta el juego por ella, con el
guion de `juego: sin_efecto:`: escrito una vez, en el idioma del juego, en vez
de sesenta veces repartidas por el mapa.

**Tres pasos nuevos de guion**, que es donde vive este genero entero:

  - `quitar: [x, y]` borra una casilla del mapa. Es la otra mitad de coger
    algo: la llave que te llevas deja de estar dibujada en la mesa. Lo que se
    ve en su sitio lo dice `debajo:` en la leyenda -la mesa pelada, no un
    agujero con forma de pared-;
  - `llevar: [x, y]` pone al jugador en otra casilla. Es la puerta: senalas,
    se abre y apareces en la otra punta del mapa;
  - `acabar: si` termina el nivel. Aqui no hay casilla de meta que pisar, asi
    que es la unica manera de terminar algo -y con el ultimo nivel, de
    terminar el juego-.

**El juego de ejemplo: `ngplat nuevo --genero grafica`.** Dos habitaciones -el
estudio del abuelo y el sotano-, un retrato con el que se puede hablar, un
farol, una llave, una trampilla que pide las dos cosas y un arcon que no cede
con las manos. Se juega entero y se resuelve; el bot del kit lo comprueba en
cada vuelta de pruebas, y otra prueba quita la barra del sotano para
asegurarse de que sin ella **no** se acaba: si tambien se acabara, el puzle no
estaria pidiendo nada.

**El bot aprendio a jugar a esto.** El de "¿se puede terminar?" no busca aqui
ningun camino -un cursor va a donde quiera- sino que va a cada casilla que
contesta a algo y le prueba los cuatro verbos, una y otra vez, barajando el
orden en cada vuelta. Es a lo bruto a proposito: es exactamente lo que hace un
jugador cuando se atasca, y si probandolo todo el juego no se acaba, es que no
tiene solucion.

Y como siempre: el mismo `game.yaml` compila para las siete maquinas, el
preview del navegador y el motor en C deciden lo mismo frame a frame (la traza
de paridad mira ademas que verbo esta puesto), y hay 242 pruebas de
jugabilidad y 52 de paridad detras.

## 1.28

**Que pase algo: guiones, variables y cuadros de texto.** Hasta aqui el kit
sabia describir **un mundo** -como se salta, que hay en el mapa, que pega- pero
no habia forma de decir que **pase algo**: que al pisar una casilla se abra una
puerta, que un cartel avise, que la segunda vez que pasas la cosa haya
cambiado. Era la unica cosa que este README reconocia que no hacia, y ya la
hace.

**`variables:` es la memoria del juego.** Numeros con nombre, hasta 32, con su
valor de salida. Son de la **partida** y no del nivel: sobreviven a cambiar de
nivel y a perder una vida, que es lo que permite que el juego se acuerde de lo
que hiciste dos niveles atras.

**`guiones:` es lo que la mueve.** Una lista de pasos, no bloques que se
arrastran: aqui el proyecto es texto a proposito -se lee, se compara, se mete en
git y el editor lo reescribe sin tocar tus comentarios-, y un guion tambien. Los
pasos son ocho: `decir`, `esperar`, `poner`, `sumar`, `si` (con `pasos:` y
`si_no:`), `sonido`, `dar` e `ir_a_nivel`.

Dos decisiones que se notan al jugar:

  - **los pasos que no esperan corren todos en el mismo frame.** Poner tres
    variables y dar un objeto cuesta un frame, no cuatro. Si cada paso durase
    uno, abrir una puerta y avisar de ello tardaria un cuarto de segundo en
    cosas que el jugador ni ve;
  - **mientras hay guion, la partida no corre**: ni el jugador, ni los bichos,
    ni el reloj. Es lo mismo que hace la parada del impacto al acertar un golpe,
    y por la misma razon: un cuadro de texto mientras te matan por detras no es
    un cuadro de texto, es un adorno.

**Los disparadores.** Un simbolo de la leyenda con `guion:` lanza ese guion al
**entrar** en la casilla -no mientras la pisas, o un cartel te hablaria sesenta
veces por segundo- y con `una_vez: si` solo la primera vez de toda la partida.
Un disparador puede ser ademas cualquier otra cosa: aire, suelo o plataforma. Y
un nivel puede lanzar uno al empezar (`guion:` en el nivel), que es por donde un
juego cuenta algo antes de dejarte jugar.

**El cuadro de texto, en las siete maquinas.** Dos lineas de 36 caracteres en el
marcador. Los 36 no son un capricho: es lo que cabe en la mas estrecha de las
siete dejando margen, y el marcador es lo unico libre sin tapar el juego. El
texto se parte por palabras **en el compilador** y en la ROM quedan las cadenas
ya hechas, rellenadas a lo ancho: escribir una linea borra lo que hubiera debajo,
asi que ninguna maquina necesita una funcion de borrar propia. Partir por
palabras hay que hacerlo mirando hacia adelante, y eso en un 68000 a 7 MHz se
pagaria sesenta veces por segundo para siempre; aqui se paga una vez.

**El genero de aventura lo usa de verdad.** Sale con guion de bienvenida en cada
nivel y un cartel en el segundo que sabe cuantas veces lo has leido: la primera
explica y las demas se rien de ti. Es el ejemplo mas corto de para que sirve una
variable.

**El bot pasa los cuadros de texto**, y eso encontro un detalle del que no me
habia dado cuenta: el cuadro avanza con el **flanco** de la tecla, asi que
tenerla apretada no pasa de pagina. Es a proposito -si no, un texto de tres
paginas se lo comeria la pulsacion con la que se acaba el anterior- pero un bot
que dejaba el boton apretado se quedaba mirando la primera pagina para siempre.
Ahora pulsa a golpes.

**Y la traza de paridad mira los guiones**: por cual va, en que paso, que pagina
de texto se ve y cuanto valen las variables. Sin eso, dos interpretes podrian
decidir distinto mientras el jugador acabara en el mismo sitio, que es justo lo
que pasa cuando el guion **para** la partida.

### Un aviso que faltaba

Un simbolo que este en la leyenda **y** en `spawns:` no dibuja nada: gana el
spawn y la casilla se queda vacia. Ahora se avisa. Callarlo es dejar que alguien
pase una tarde preguntandose por que su disparador no dispara, que es
exactamente lo que paso escribiendo esto.

## 1.27

**Un genero nuevo: el templo de kung-fu**, al estilo del Bruce Lee de 1984. Es
el octavo, y no es "plataformas con lianas": lo que lo hace ese juego y no otro
son cuatro cosas que van juntas y que antes no se podian escribir.

**1. Los que te persiguen no son de la pantalla: son tuyos.** Un enemigo con
`tenaz: si`, en un juego de `camara: pantallas`, vuelve a entrar por el borde
por el que entras tu cada vez que cambias de cuadro. No es un detalle: cambia
lo que significa una pantalla. Sin ellos, cada cuadro es un puzle que se
resuelve con calma y el bicho de al lado se queda al lado; con ellos,
entretenerse cuesta y volver sobre tus pasos es meterte de cabeza en el que
venia detras.

**2. Se pegan entre ellos.** Con `entre_ellos: si` el golpe de un enemigo le
hace dano a otro enemigo que tenga delante. Suena a detalle y es media
mecanica: dos perseguidores duros dejan de ser dos problemas y pasan a ser una
herramienta, porque colocarlos para que se crucen y quitarte de en medio es lo
unico que tienes cuando no puedes con ninguno de los dos.

**3. Se trepa, y una liana no es una escalera.** `tipo: liana` en la leyenda y
`trepa:` en el jugador. A una escalera se sube desde el suelo y va en diagonal;
a una liana **te agarras en el aire**, se sube recta y desde ella se salta a
donde sea con impulso. Es el camino a lo que esta arriba y la manera de
quitarte de en medio, y un golpe te tira de ella, asi que trepar delante de un
bicho es una decision y no un tramite.

**4. La patada voladora.** `patada:` y `dano_patada:` dentro de `ataque:` hacen
que pegar sin pisar suelo sea **otro golpe**: su alcance, su dano y su dibujo.
Es lo que convierte el salto en un ataque en vez de en una manera de moverse.
Por eso los fotogramas del genero son de 32x32: un golpe que llega al doble
tiene que **verse** el doble de largo, o el jugador no entiende por que ese ha
entrado y el otro no.

**Y el juego de ejemplo entero.** `ngplat nuevo mitemplo --genero kungfu` saca
dos niveles de cuatro pantallas: EL PATIO DEL TEMPLO ensena de una en una -las
vigas, la liana y Yamo, los fosos, el ninja y la puerta- y LAS ENTRANAS ya no
ensena, usa. La puerta no se abre hasta que estan todos los faroles (`efecto:
llave` y `llaves:` en el nivel), y en el segundo nivel hay siete para seis: el
que sobra es para que puedas elegir entre trepar por el o quedarte abajo
peleando. Arte propio -Bruce, Yamo, el ninja, el farol, el templo y una pared
de fondo que va como capa- y musica pentatonica.

**El bot aprendio a trepar.** El boton "se puede terminar?" del editor -y la
prueba `tests/test_niveles.py`- usaban un bot que anda a la derecha y salta lo
que se le pone delante. En un juego donde lo que hay que coger esta arriba, eso
se planta delante de la salida cerrada sin entender por que. Ahora, cuando el
juego lleva lianas, busca el camino de verdad: un mapa de casillas donde de una
a otra se **anda**, se **salta** o se **trepa**, que son las tres maneras de
moverse que tiene el jugador. Con eso termina los dos niveles sin morir, y hay
un control que quita la liana de una pantalla y exige que entonces no se pueda.

### Tres fallos que encontro la prueba de paridad

El motor en C y el del navegador se comparan frame a frame, y montar este
genero saco tres cosas que llevaban ahi desde que se escribieron:

- **Empezar un nivel contaba como cruzar una puerta.** En C, la comprobacion de
  "he cambiado de pantalla?" vivia dentro de la camara, y al reaparecer tras
  perder una vida la camara se movia de la sala donde te habias muerto a la de
  la salida. Eso disparaba a los tenaces: aparecian pegados a ti nada mas
  revivir y en un sitio que no era el que dice el mapa. Ahora es un paso
  aparte, y solo lo llama el frame.
- **El fuego amigo no llegaba al navegador.** `entre_ellos:` se leia del
  game.yaml y se generaba en el C, pero **no se escribia en los datos del
  preview**: en el navegador -y por tanto en el editor y en el bot- los
  enemigos nunca se pegaron entre ellos.
- **Y en el preview la caja del de al lado se leia mal** (`entityDef(o)` en vez
  de `entityDef(o).actor`), asi que aunque hubiera llegado, la comprobacion de
  choque habria fallado siempre.

### Y una prueba de emulador que medía mal

La del Jaguar comprueba que el marcador no salga dos veces mirando si hay texto
**por debajo** de su franja. La franja estaba puesta en 24 lineas, que es lo que
mide el marcador en pantalla, pero la captura del emulador trae ocho lineas de
borde por arriba: un juego que use las tres filas del marcador -puntuacion,
llaves y vida, que es justo lo que ensena el de kung-fu- daba por "repetido" su
propia tercera fila.

## 1.26

**El castillo, amueblado.** La 1.25 dejo el genero isometrico corriendo a 60 en
las seis maquinas, pero con las habitaciones a medio vestir: cuatro o cinco
cubos por sala porque no cabian mas. Ahora caben, y el ejemplo los usa.

**Y con ellos aparece la pieza que faltaba: el escalon.** La tabla de relieve
decia desde el principio que lo que levanta cuatro pixeles o menos **se sube
andando** -es de lo que vive el genero: para llegar arriba hay que buscar el
escalon- y el juego de ejemplo no tenia ninguno. No por olvido: un cubo de 4 se
dibuja en 32x20 y los fotogramas van de 16 en 16 en las siete maquinas, asi que
no habia forma de dibujarlo. La tiene: lo que tiene que cuadrar no es lo alto
que sea el cuadro sino **donde se apoya el cubo dentro de el**. El compilador
ya lo comprueba asi -`desplazamiento: [8, alto_del_cuadro - 24]`, con el cuadro
tan alto como haga falta y nunca mas bajo que el prisma-, y el escalon se
dibuja en 32x32 con el prisma pegado abajo.

**Las doce habitaciones, rehechas y comentadas una a una.** La de entrada pone
un escalon, una losa y un pincho uno al lado de otro -lo que se anda, lo que se
salta y lo que mata-; la tercera es una tapia de losas con la llave detras, que
es la primera vez que el juego pide subirse a algo para llegar a alguna parte;
y en las mazmorras esta la escalera entera del genero: del suelo a una losa de
16 y de la losa a un pilar de 32, que desde abajo no se alcanza porque un salto
sube 23 pixeles.

**El bot no sabia saltar en esta vista, y por eso los niveles no podian pedir
un salto.** En la isometrica el salto no se corrige en el aire: se despega con
la velocidad que se lleve encima y se cae donde sea. El bot saltaba en cuanto
pisaba suelo y andaba hacia el cubo, salia de lado, aterrizaba en la casilla de
al lado y volvia a intentarlo, en bucle, delante del mismo cubo. Ahora se
endereza antes: anda por el eje que toca hasta ponerse en linea y **con el otro
eje parado del todo**, y entonces salta. La friccion se come la velocidad en
dos frames, asi que esperar no cuesta nada y a cambio el salto sale recto. Con
eso el bot termina los dos castillos con las tapias puestas.

**Y en el Amiga y en el ST, los cubos se repintan por trozos.** Un cubo de la
sala esta pintado dentro del mapa de bits, y solo hay que volver a ponerlo
cuando un actor que se mueve le repinta el suelo por encima. Hasta ahora se
repintaba **entero**: ocho trozos por un muro cuando el rastro de un bicho
tocaba uno. Medido en un Atari ST: una sala de seis cubos **con una arana
dentro** se le iba a 12 notas de 16 -o sea a 30-. Repintando solo los trozos
borrados, 16 de 16. Es lo que permite que las salas amuebladas lleven bichos.

Medido en el ejemplo de la 1.26, con la sala mas cargada que monta (nueve cubos,
el fantasma y los pinchos) como sala de entrada: **16 notas de 16 en las cinco
maquinas que se pueden medir aqui** -Mega Drive, Amiga, Atari ST, Jaguar y Neo
Geo-, y la Neo Geo gasta 146.674 ciclos de los 200.000 que da un frame.

## 1.25

**Un genero nuevo: juegos isometricos al estilo Knight Lore.**

Es la vista que mas cosas cambia de todas las que trae el kit, porque cambia
hasta lo que significa el mapa. Con `vista: isometrica`:

1. **El mapa ya no es lo que se ve: es la planta de la sala.** Cada simbolo de
   la leyenda lleva un `alto:` en pixeles y con ese numero se escribe el
   escenario entero: 0 es suelo, 4 un escalon que se sube andando, 16 un cubo
   al que hay que saltar, 32 dos alturas y 48 una pared. Lo que te frena no es
   el tipo de la casilla de al lado sino lo alto que esta comparada con tus
   pies, y ese solo numero hace de suelo, de escalon, de cubo y de muro.
2. **Se salta de verdad, y saltar es la forma de esquivar.** La altura es la
   tercera coordenada, con la gravedad de siempre. Por encima de un pincho no
   pasa nada, y por encima de un bicho tampoco: en esta vista dos que no se
   cruzan en altura no se tocan. El salto no se manda en el aire -al despegar
   decides y hasta caer no se cambia- pero **el impulso se guarda**, asi que
   para subirse a un cubo que tienes pegado no hace falta carrerilla.
3. **El mando va a los ejes del mapa**, que en pantalla salen en diagonal. Las
   diagonales del mando dan los cuatro lados rectos de la pantalla.
4. **La camara ensena la sala en la que estas** y salta a la siguiente al
   cruzar. Una sala son 8x8 casillas y el mapa se reparte en salas enteras. Lo
   que pasa en las demas habitaciones esta en pausa, y **solo existen los cubos
   de la que se ve**: de eso vive el que un castillo de seis habitaciones quepa
   en las sesenta y cuatro entidades de una maquina de 1985.
5. **Los jugadores entran en la fila de dibujado.** Aqui hay un detras de
   verdad -uno se mete tras un cubo cada dos pasos-, asi que ya no se pintan al
   final, encima de todo: van colocados por profundidad como cualquier otra
   cosa. Los seis dibujantes de maquina pasan a tener **un solo bucle**.

**El dibujo sale de dos sitios nuevos.** `cubos:` son los prismas con los que
se pinta cada casilla levantada -un cubo de `alto` pixeles se dibuja en 32 x
(alto + 16), con caja `[16, 16]` y desplazamiento `[8, alto - 8]`- y `sala:` es
el dibujo de una habitacion, un rectangulo del propio tileset que se pega en
todas: las dos paredes del fondo y el suelo de 8x8 casillas. Repintar ese
rectangulo cambia el castillo entero sin tocar nada mas.

**Las paredes del fondo no son cubos, y esa es la diferencia entre ir a 60 y a
30.** Un cubo es un sprite que hay que ordenar por profundidad y volver a
dibujar sesenta veces por segundo. Las dos paredes del fondo de una habitacion
son quince casillas, y puestas como cubos la cuenta no sale: medido en una Mega
Drive de verdad, 479 lineas de trabajo para las 262 que dura un frame, o sea el
juego entero a la mitad de velocidad; en el Amiga y en el ST, la melodia pasaba
de 16 notas de 16 a 8 y el jugador parpadeaba. Y no hacen falta: una pared del
fondo esta **detras de todo** por definicion, nunca tapa a nadie. Asi que
vienen pintadas en `sala:`, con una puerta en medio de cada una, y en el mapa
se escriben con un simbolo que lleva `cubo: pintado`: para al que anda igual
que un muro y no se dibuja nada encima. Donde esa puerta no lleva a ninguna
parte se tapia con un cubo de muro de verdad, que es el unico de la pared. Con
eso una habitacion cuesta cinco cubos en vez de veinte.

**Y ademas se ha puesto barato lo que si es un cubo**, que es lo que deja sitio
para amueblar una habitacion:

- la fila de dibujado apunta la hondura de cada uno **una sola vez** por frame
  en vez de preguntarla en cada comparacion (145 lineas de las 262 en la Mega
  Drive, medidas), y lo que esta en otra habitacion ni entra en la fila;
- donde cae cada cubo en la pantalla se saca **al montar la sala** y no en cada
  frame: no se mueven mientras no cambies de habitacion (otras 35 lineas);
- en el Amiga y en el ST los cubos se pintan **dentro del mapa de bits**, como
  el suelo, y solo se vuelven a poner los que pisa un actor que se mueve. Un
  cubo de 32x64 son ocho trozos que borrar y ocho que volver a pintar en cada
  frame, y con cinco o seis por habitacion las dos maquinas perdian el frame.

Medido en el juego de ejemplo, ahora: la Mega Drive, el Amiga, la Jaguar y la
Neo Geo tocan las 16 notas de 16 de la melodia -o sea que van a 60- y el Atari
ST, 13; la Neo Geo gasta 124.440 ciclos de los 200.000 que da un frame.

**Y el editor edita habitaciones.** Al entrar no sale una cuadricula de tiles:
salen las salas dibujadas en isometrica, con sus cubos y sus bichos puestos
donde van a estar jugando, y el raton pincha en el rombo. La rejilla son los
rombos de la planta y la paleta ensena cada casilla con su cubo y su altura
-"solido: muro (alto 48)"-, que es lo que hace falta para no confundir una
pared con un escalon. Todo lo demas del editor sigue igual, porque se sigue
pintando sobre el mismo mapa de texto: mismo lapiz, mismo relleno, mismo
deshacer.

**El juego de ejemplo** es EL CASTILLO: dos niveles de seis habitaciones cada
uno. El primero ensena el relieve -tres llaves repartidas y la salida al fondo-
y el segundo anade el puzle: la salida esta detras de una puerta con un
talisman grabado y el talisman esta en la otra punta del piso de arriba, asi
que hay que cruzar el nivel entero, volver y bajar.

**Dos cosas que estaban rotas y no se sabia:**

- **La Mega Drive no sabia dibujar sprites de mas de una fila de tiles.** Un
  actor de 16x32 o de 32x64 se pintaba con un sprite de mas de cuatro celdas de
  alto, que el VDP recorta, y ademas con los datos entrelazados: salia una
  columna de tiras sin sentido. No se habia notado porque hasta ahora todo lo
  que traia el kit media una sola fila de tiles. Ahora los dibujos se guardan
  en trozos de 32x32 -lo mas grande que cabe en un sprite- y se pintan uno por
  trozo. Con dibujos de una fila el resultado es **byte por byte el mismo** que
  antes y encima gasta menos sprites.
- **Los tiles repetidos del tileset se guardaban tantas veces como aparecian.**
  El suelo de una sala isometrica son 128 tiles del PNG y once distintos; ahora
  se guarda uno de cada. Ahorra ROM en las siete maquinas -la Mega Drive baja
  de 856 a 324 tiles de 8x8 en el juego de ejemplo- y es lo que hace que la
  vista isometrica quepa en los 192 patrones de la PCG del X68000.

**Y dos cosas mas que estaban mal:** al abrir un cerrojo su puerta se quedaba
dibujada -y atravesable- hasta salir de la habitacion, porque los cubos de la
sala se montaban una vez y no se volvian a mirar; y una sala con mas cubos de
los que caben se quedaba **sin un solo cubo**, porque al llenarse la lista se
salia sin apuntar cuantos habia.

**Lo que se comprueba:** catorce pruebas de jugabilidad nuevas (el escalon que se
sube andando, el cubo que hay que saltar, la pared que no, caerse al salir de
un cubo, el impulso que se guarda, saltar por encima de un pincho y de un
bicho, las salas que se montan y se desmontan, lo que no corre en la habitacion
de al lado, la fila de dibujado, la pared pintada que para y no cuesta un cubo,
lo que esta en otra sala y no entra en la fila, y la puerta que deja de
dibujarse en cuanto se abre), tres de paridad C/JS -con un control que
pone todo el relieve a cero y exige que entonces el jugador llegue mas lejos-,
siete del editor isometrico, y el bot termina los dos castillos, con un control
que quita el talisman del mapa y exige que entonces la puerta no se abra;
ademas, una prueba de compilacion que exige que las paredes del castillo no
cuesten un cubo y que ninguna habitacion pase de ocho.

## 1.24

**El genero de tortas, rehecho: ahora es una pelea.**

Lo que habia era un enjambre. Siete matones andaban en linea recta hacia ti,
te hacian dano **al rozarte** y acababan literalmente encima -medido: cero
pixeles de distancia-, asi que lo unico que se podia hacer era machacar el
boton y perder. Eso no es Double Dragon, es un empujon.

Ahora un enemigo con `golpe:` hace las cuatro cosas que hace un luchador, y
las cuatro se notan al mando:

1. **Se coloca y no se te mete dentro.** Se acerca hasta donde le llega el
   brazo y ahi se para. Y **te rodean**: cada uno tiene su lado, asi que no se
   hace una fila delante de ti.
2. **Espera su turno.** `agresivos:` dice cuantos pueden estar pegando a la
   vez -dos, como en los recreativos-; el resto rondan repartidos a lo ancho
   de la calle. Es el numero mas importante del genero y el que menos se ve.
3. **Se le ve venir.** `preparacion:` frames de aviso antes de soltarlo. Sin
   eso no se puede esquivar y el juego es injusto.
4. **Deja una ventana.** `recuperar:` frames plantado despues. Ese hueco es tu
   turno, y de ahi sale el ritmo de la pelea.

Y en la vista de cinta **rozar ya no hace dano**: lo que te lo hace es su
golpe. Es la diferencia entre un obstaculo y un rival.

**El impacto.** Al acertar, el mundo se para cuatro frames -nueve en el
remate- y al tumbar a alguien la pantalla tiembla. Es el truco mas viejo del
genero y el que mas se nota: sin esa parada el puno atraviesa al otro y no se
siente nada. El mando **no se apunta** durante la parada, asi que lo que se
pulse dentro sigue contando: encadenar es un ritmo, no un examen de reflejos.
Y el que cobra **se tambalea** unos frames, que es el hueco por el que entra
el golpe siguiente.

**Tres golpes nuevos**, que son los tres verbos que le faltaban:

- **Codazo hacia atras**: si el que tienes encima esta detras y delante no hay
  nadie, te giras solo al pegar. Girarse a mano con tres alrededor es
  imposible.
- **Patada en salto**: pegar por el aire vale por un remate y tumba. Es la
  forma de meterse en un grupo, y cuesta algo -en el aire no se corrige-. Su
  caja se estira hasta el suelo, que si no la patada no le daria a nadie.
- **Carrera con doble toque** y **hombro**: dos toques seguidos en la misma
  direccion y corres vez y media mas rapido; pegar en carrera tumba y **gasta
  el esprint**, asi que es uno por carrera y no un boton de tumbar.

Y una regla que cambia como se juega: **al que ya ha empezado a soltar el
golpe no lo para un puno normal**. Hay que apartarse en profundidad, saltarle
por encima o gastarle algo fuerte. Si un puno cualquiera lo cortara, bastaria
con pegar sin parar y volveriamos a lo de antes.

Las dos calles del proyecto de partida estan rehechas para esto: grupos de dos
y de tres en vez de siete, repartidos a lo ancho. Con el sistema de fichas, la
dificultad no la hace cuantos hay sino **quienes** -el grande avisa mas pero
pega el doble- y cuanto sitio te dejan.

Medido antes y despues, con el mismo jugador automatico: antes acababa con los
enemigos a cero pixeles y perdia; ahora limpia las dos calles con tres golpes
recibidos de seis de vida, y el aviso de los enemigos pasa de 9 frames a 140.

Tambien: la prueba de paridad compara el genero entero (la IA decide media
docena de cosas por bicho y por frame), y de paso caza un fallo que ya estaba:
al volver a empezar un nivel, el motor en C conservaba la fase del luchador
que hubiera ocupado antes ese hueco de la lista, asi que un maton podia
aparecer ya pegando. El preview creaba las entidades nuevas y no lo hacia.

## 1.23

**Sexto género: una aventura, al estilo Dizzy.**

```bash
ngplat nuevo miaventura --genero aventura
```

Se ve de lado, como el de plataformas, pero no va de saltar bien: va de
**llevar la cosa correcta al sitio correcto**. Tres piezas nuevas del motor, y
las tres se pueden usar sueltas en cualquier juego:

- **La bolsa** (`efecto: llevar`). Un objeto así **no se gasta al tocarlo**: se
  guarda, y caben tres. Con que haya uno en el juego, el botón de acción deja
  de atacar y pasa a **soltar** lo primero de la bolsa a tus pies, y el
  marcador enseña lo que llevas por su `marcador:`. Si la bolsa está llena, el
  objeto se queda donde estaba: esa es la decisión que hace el juego.
- **Los cerrojos** (`tipo: cerrojo` + `abre_con:`). Una casilla que frena como
  una pared hasta que apareces con lo que pide; al abrirla se gasta el objeto y
  el paso se queda abierto para siempre. Una puerta de varias casillas seguidas
  es **una** puerta: se abre entera y cuesta un solo objeto. Y lo que pide
  tiene que existir y tiene que ser de los que se llevan, o `ngplat` no
  compila.
- **El salto fijo** (`salto_fijo: si`). En el aire no se manda: al despegar
  decides hacia dónde vas y con cuánto impulso, y ni soltar el botón acorta el
  salto. Suena incómodo y es justo lo que hace que cada salto sea una decisión;
  para subir un escalón hay que despegar **antes** de llegar a él.

El proyecto de partida son dos niveles de **cuatro pantallas** cada uno, con la
cámara de `pantallas` (sin scroll, un cuadro por sitio) y la misma cadena de
tres contada de dos maneras: EL VALLE en orden —la llave abre la puerta, detrás
el cubo apaga la hoguera, detrás el pico tira la pared— y LA CUEVA desordenada,
donde el pico y la llave se cogen juntos y hacen falta en pantallas distintas.
Y sus dibujos: el huevo, la araña, el murciélago, los tres objetos del puzle y
diez tiles de valle y de cueva, en los dos estilos.

**Lo que encontró la prueba de paridad.** El cerrojo frenaba en el preview y
**no** en el motor en C: `np_blocks` no lo contaba, así que en las siete
máquinas se podía atravesar una puerta cerrada. No lo vio nadie jugando —lo
vio la traza, al primer género que usa cerrojos—. De paso, la traza ahora lleva
la bolsa y las casillas abiertas, para que la próxima vez se vea antes.

**Y lo que encontró la de direcciones impares.** La bolsa son tres huecos
seguidos que se recorren en bucle, y gcc junta dos lecturas de byte pegadas en
una sola de palabra: con la bolsa en una dirección impar, esa palabra es un
*address error* y el 68000 **se para en seco** —la Mega Drive, el Amiga y el
Atari ST se quedaban con la imagen congelada al arrancar—. Los huecos pasan a
ser palabras, que caen siempre en par y no hay nada que juntar mal. La
comprobación estática, además, ahora sigue la paridad del registro base: gcc
coge a veces una base impar a propósito (`lea %a2@(27),%a3`) para llegar a un
grupo de campos con desplazamientos cortos, y eso daba 27 falsos positivos.

También: el marcador de las siete máquinas repinta la línea de "lo que llevas"
cuando cambia **la bolsa** (antes solo miraba llaves y munición, así que cogías
una llave y seguía enseñando lo de tres pantallas atrás), el editor llama a
cada cerrojo por lo que pide en vez de "tile" a secas, y el bot sabe que con el
salto fijo hay que despegar antes de llegar a la pared.

## 1.22

**Quinto género: yo contra el barrio, al estilo Double Dragon.**

```bash
ngplat nuevo micalle --genero barrio
```

Se ve de lado, como el de plataformas, pero no se anda por una línea: se anda
por una **franja de suelo con profundidad**, y el salto es una tercera
coordenada aparte. Eso es una vista nueva del motor, `vista: cinta`, y de ella
sale el género entero: dos que no están a la misma profundidad **no se tocan**,
y al saltar tu caja sube con el dibujo, así que el puñetazo de abajo te pasa
por debajo.

El truco para que la tercera coordenada no costara una línea de código en las
siete máquinas: **`y` sigue siendo dónde se dibuja** y la altura se guarda
aparte. Así los siete dibujantes no se enteran de nada, dos cajas se tocan solo
si coinciden en profundidad **y** en altura —que es justo la regla del
género—, y quien necesita saber por dónde se anda (los choques y la cámara)
suma la altura y tiene la línea del suelo.

Lo que trae el género:

- **La serie de golpes** (`combo:`). Puño, puño y remate: apretar otra vez
  antes de que se acabe `ventana:` encadena el siguiente, y el último hace
  `dano_remate:`, **tumba** al que lo cobra (`derribo:`) y lo manda deslizando.
  Uno tumbado ni decide nada ni te hace daño, que es lo que hace que rematar
  sirva de algo. Con `combo: 1` no hay serie y el motor ni lo mira.
- **El agarre** (`agarre:`). Al que se tambalea de un golpe se le coge
  tocándolo: con acción, rodillazos; con salto, **por encima del hombro**. El
  que sale lanzado vuela con su propia altura y su arco, se estrella al caer y
  aterriza derribado. Es la única vez que una entidad —y no el jugador— usa la
  tercera coordenada.
- **La cámara con cerrojo.** Mientras quede alguien vivo en pantalla, la vista
  no avanza. No se configura: es lo que convierte un pasillo en una pelea, y
  sin ello el juego se pasa andando. Hacia atrás sí se mueve, porque lo que se
  cierra es el paso y no la vista.
- **El que te pega se aparta.** Sin eso, tres matones a la vez te matan en dos
  segundos: en cuanto se acaba el parpadeo vuelven a darte. Ahora pegan y
  reculan, como en los recreativos. Solo en esta vista; los demás géneros
  siguen exactamente igual.
- **Los actores se pintan de más lejos a más cerca**, en las siete máquinas y
  en el preview. En un juego donde todo el mundo se pisa, sin eso no se
  entiende quién está delante de quién. Fuera de esta vista el orden es el de
  siempre y no cuesta un ciclo.

El proyecto que sale trae dos calles (LA CALLE y EL DESCAMPADO) con sus dibujos
propios —el héroe con su chaqueta, dos clases de matón, el jefe, los barriles,
el bate y el pollo—, cuatro canciones y una calle de 48 × 14 donde lo que
importa no es el dibujo del suelo sino dónde se planta cada grupo.

**El bot también aprendió a pelear.** El que comprueba que un nivel se puede
terminar andaba hacia la derecha; en un juego con cerrojo eso no lleva a
ninguna parte. Ahora hace lo que haría cualquiera: se cuadra en la profundidad
del que tiene delante, le pega, y si lo agarra **lo lanza**; y si algo se le
pone por medio —una valla—, lo rodea cambiando de profundidad en vez de
insistir contra ella.

**Arreglado de paso**: el cuerpo a cuerpo solo existía en vista lateral
(`np_melee_update` no se llamaba desde ningún otro sitio), y el guardia de «no
toques dos veces con el mismo golpe» miraba el parpadeo del enemigo en vez del
golpe, así que una serie de tres solo acertaba el primero.

**Y una cosa que enseñó el Atari ST**, que es la máquina más justa de las
siete. Pedir el orden de dibujo estaba bien; **leerlo** dentro del bucle que
pinta a todos los actores le costaba lo bastante como para perder el vblank, y
la música —que va por frames— empezaba a sonar lenta. El índice se resuelve
ahora al compilar (`NP_DIBUJO`, en el `gamedata.h` de cada juego): en uno de
cinta mira la lista y en cualquier otro es `i`, así que el bucle de siempre
queda exactamente como estaba. Lo pilló la prueba que arranca el disquete del
ST en un emulador de verdad, que es justo para lo que está.

Pruebas nuevas: la vista de cinta entera (que se salta y se vuelve al mismo
sitio, que el salto sube el dibujo y no la fila por la que se anda, que
saltando no se atraviesan las paredes y que el daño se cobra con los pies en el
suelo), la serie de golpes, el agarre con su lanzamiento, el cerrojo de la
cámara con su control de que es solo de esta vista, la paridad C/JS de todo
ello —con sus mutantes: cambiando la gravedad del salto en el C la traza se
separa, y el mismo juego sin serie o sin agarre da otra traza—, que las dos
calles se pueden limpiar con el bot y que sin puños no se pasa de la primera, y
que el proyecto se genera para las siete máquinas.

## 1.21

**Cuarto género: la mazmorra, al estilo Gauntlet.**

```bash
ngplat nuevo micripta --genero mazmorra
```

Se ve desde arriba como el de comando, pero se juega de otra manera: el nivel no
es un camino sino un **laberinto** de 20 × 28 casillas que se ve casi entero, y
lo que decide la partida no es la puntería sino por dónde tiras. Tres cosas
nuevas del motor, las tres iguales en las siete máquinas y en el preview:

- **`desgaste:`, la vida que se gasta sola.** Con `vida: 200` y `desgaste: 12`
  el jugador pierde un punto cada doce frames: la partida es una cuenta atrás de
  cuarenta segundos que solo para la comida (`efecto: salud`). No respeta la
  invulnerabilidad —el parpadeo te salva de los golpes, no del hambre— y al
  llegar a cero te mueres como de un golpe. Con la vida por encima de nueve el
  marcador deja de dibujar cuadrados y **escribe el número** (`LIFE 184`), que
  es lo que hacía el Gauntlet.
- **`generadores:`, los nidos que sueltan bichos sin parar.** Cada uno saca su
  enemigo cada `cada:` frames hasta que lo revientas, con un `tope:` de bichos
  suyos vivos a la vez y su propia `vida:`. Mientras siga en pie, matar lo que
  sale no sirve de nada: esa es la regla que le da la vuelta al juego. No hace
  daño al tocarlo —se le pega, no te pega—, y es un actor como los demás, así
  que se dibuja y se anima en las siete máquinas sin una línea de código por
  máquina.
- **`efecto: bomba`, la poción que limpia la pantalla.** Hace daño a todo lo que
  se ve en ese momento —enemigos, nidos y rompibles—, y solo a eso: la *smart
  bomb* de siempre, que vale lo que valga el momento en que la cojas.

El proyecto que sale trae dos laberintos (LA CRIPTA y EL FOSO), cuatro
enemigos con su guardián de jefe, dos clases de nido y la meta cerrada con una
llave que está al otro lado del mapa: hay que dar la vuelta entera con el reloj
corriendo, y eso es el género.

**Y el bot ahora va a por la llave.** El que comprueba que un nivel se puede
terminar (el del botón «¿se puede terminar?» del editor y el de las pruebas)
iba derecho a la meta desde arriba: en una mazmorra con la meta cerrada se
quedaba dando vueltas. Ahora decide igual que una persona —primero comida si le
queda poca vida, después la llave que falte, y la meta al final— y mide el
avance por lo que le queda de camino **hasta lo que busca ahora**, que es lo
que le deja bajar a por la llave sin creerse atascado.

**Arreglado de paso: el editor no conocía a los prisioneros ni a los nidos.**
Su tabla de tipos se paraba en el rompible, así que un `R` de prisionero (desde
la 1.17) o un `n` de nido caían en la lista de objetos: no salían en la paleta,
no se podían pintar y en el mapa se dibujaban como si fueran otra cosa. Ahora
salen los seis tipos con su nombre y su dibujo, y el aviso de «demasiadas
entidades» cuenta también los bichos que pueden tener fuera los nidos.

**Y otro del validador**: un nombre repetido en dos secciones no compilaba
—`ngplat` lo dice— salvo si una de las dos era `prisioneros:` o
`generadores:`, que se quedaban fuera de la comprobación. Ahora se miran las
seis, dos a dos, así que añadir una séptima no vuelve a dejar un hueco.

**En el preview**, el botón de saltar ya no dice «lanzar granada» siempre: dice
el arma secundaria que lleve el juego (en la mazmorra, «lanzar pocima»).

Pruebas nuevas: los dos laberintos se terminan con el bot (y si se tapia el
rincón de la llave, lo dice); la paridad C/JS del desgaste, de los nidos y de la
poción, cada una con su comprobación de que la mecánica está de verdad (la vida
baja de punto en punto; los mismos nidos dormidos dan otra traza; la poción
suma los puntos de los tres bichos que revienta); el proyecto entero se genera
para las siete máquinas y los generadores llegan a su `gamedata.c`; el marcador
de tres cifras, compilando el motor de verdad; el editor con un juego que trae
nidos; que con la vida corta el bot solo termina los laberintos si para a
comer, y cambiando la comida por tesoros ya no llega; y, encendiendo una Mega
Drive emulada, que el marcador **baja solo** sin tocar el mando.

El `ngplat comprobar` también cuenta ahora los prisioneros y los generadores
que trae el proyecto, que antes no salían por ningún lado.

## 1.20

**Séptima máquina: el Amiga 1200, con AGA.**

```bash
ngplat compilar --sistema amiga1200
```

Es el mismo Amiga y comparte el motor entero —bitplanes, blitter, copper y
Paula—, pero con el chipset AGA sacando pecho. Es un destino aparte y no una
opción del otro porque su disquete **pide una máquina AGA**: en un A500 los ocho
bitplanes no existen y no se vería nada.

| | Amiga (OCS/ECS) | Amiga 1200 (AGA) |
|---|---|---|
| Bitplanes | 5, o 3+3 en doble plano | **8**, o 4+4 |
| Colores a la vez | 32, o 7+7 | **256**, o 16+16 |
| Por canal | 4 bits (4096 en total) | **8 bits** (16,7 millones) |
| CPU | 68000 a 7 MHz | 68EC020 a 14 MHz (`-m68020`) |
| RAM chip | 512 KB | 2 MB de serie |

Lo que más se nota no son los 256 colores sino que **no se redondea ninguno**:
el OCS guarda cuatro bits por canal, así que todo lo que dibujas se acerca al
color más parecido de 4096; el AGA guarda los ocho que trae el PNG. Un juego con
más de 31 colores distintos, que en un A500 no compila, en el A1200 entra tal
cual y sin aproximar nada.

Tres cosas hubo que decirle al chipset:

- **Ocho bitplanes no caben en la DMA de siempre.** En baja resolución, leyendo
  de 16 bits, entran seis contados. El AGA lee de **32** (`FMODE`), cada lectura
  trae el doble de píxeles y los ocho entran; a cambio la DMA arranca ocho
  *color clocks* antes y hace diez lecturas en vez de veinte.
- **Los 256 colores no caben en los registros**, que siguen siendo 32: se eligen
  por bancos con `BPLCON3`, y como el registro es de 12 bits y el color de 24,
  cada color se escribe dos veces (los cuatro bits altos de cada canal y luego
  los bajos, con `LOCT`). Son 528 instrucciones de copper que caben de sobra
  antes de que empiece la imagen.
- **El scroll.** Leyendo de 32 en 32 bits el puntero de bitplane no mira sus
  bits de abajo, así que salta de 32 en 32 píxeles y lo que sobra —hasta 31— lo
  pone el scroll fino extendido de `BPLCON1`. Medido: andando a 1,4 píxeles por
  frame se mueve **1, 2, 1, 1, 2…**, exactamente igual que en un A500.

**Y comprobado en un A1200 emulado, no de vista:**

- el marcador se dibuja con el color **255**, y en la paleta el blanco está sólo
  en ese índice: si hubiera cinco bitplanes, saldría de otro color;
- dos casillas de `#101010` y `#1F1F1F` —que el OCS redondea a `#111111` y
  `#222222`— salen en el A1200 como `#1F1F1F`: los bits de abajo llegan;
- el disquete arranca, se juega, suena las 16 notas de su melodía, y en doble
  plano el fondo se mueve a un tercio de lo que se mueve el suelo.

En el `game.yaml`, `amiga: 256colores` y `amiga: 16colores` son los mismos dos
modos de siempre con otro nombre (`32colores` y `8colores` siguen valiendo).

## 1.19

**La pestaña «sonido» del editor.** Hasta ahora el editor cambiaba el mapa, la
física, los enemigos y los dibujos, pero para tocar un efecto o una canción
había que ir al `game.yaml` a mano. Ya no:

- **Los doce momentos** que el juego produce solo (`empezar`, `salto`,
  `doble_salto`, `moneda`, `pisar`, `golpe`, `muerte`, `meta`, `vida`,
  `disparo`, `romper`, `control`) salen listados, con sonido o sin él. En cada
  uno eliges el tipo —**notas**, **barrido** o **ruido**— y ajustas sus números.
  «Sin sonido» se lo quita; elegir un tipo en uno que estaba mudo se lo pone.
- **Botón de escuchar** en cada efecto y en cada canción, sin salir del editor
  ni volver al juego.
- **La música**, con sus frames por nota, su volumen, si va en bucle y las dos
  pistas de notas en su recuadro. Debajo dice cuánto dura una vuelta, y una
  nota que no existe sale en rojo en vez de colarse.
- Todo se escribe en el `game.yaml` como estaba escrito: los efectos en una
  línea (`salto: {tipo: barrido, desde: 320, ...}`) y las pistas en bloque, con
  sus saltos de línea. Lo que no tocas no se reescribe.

**Y lo importante: lo que se oye es lo que va a sonar.** El navegador no puede
usar el compilador del kit (es Python), así que hay un gemelo suyo en
JavaScript, `preview/np_sonido.js`, con las mismas notas, el mismo barrido y el
mismo ruido. Que los dos den exactamente los mismos pasos no se supone: hay una
prueba que los compara nota a nota sobre melodías, barridos y ruidos, y otra
que comprueba que lo que uno rechaza el otro también.

Un efecto con `muestra:` (un WAV tuyo) se puede editar sin perder el WAV: lo
que cambias es el recambio de notas para la máquina que no sabe tocar sonido
grabado.

## 1.18

**Escenarios altos en las seis máquinas.** El género comando salió con niveles
de 32 casillas de alto, y de las seis sólo cuatro los admitían: el Amiga y la
Jaguar no dibujan el escenario con un mapa de nombres sino en un mapa de bits
que hace de ventana, y ese mapa era de 704 × 256 fijos. Dieciséis casillas de
alto. Ahí no cabe un juego que se sube.

Ahora la **forma** del mapa de bits la elige el juego, y ocupa lo mismo en las
dos: los mismos bytes puestos de otra manera.

| forma | casillas | para qué |
|---|---|---|
| 704 × 256 | 44 × 16 | lo de siempre: un juego que se cruza |
| 352 × 512 | 22 × 32 | un juego que **se sube** |

No hay nada que elegir en el `game.yaml`: la decide el nivel más alto que tenga
el juego. El precio de la forma alta es que el nivel tiene que **caber entero de
ancho** (22 casillas): con dos casillas de margen no hay ventana que valga, la
cámara se pasaría el rato repintando la pantalla entera. A cambio, mientras se
sube no se dibuja nada: el escenario se pinta al entrar y el scroll vertical es
sólo mover un puntero. Si un nivel se pasa, `ngplat comprobar` lo dice con esas
palabras y no compila.

Probado subiendo una torre de 20 × 32 hasta la meta **en las seis máquinas de
verdad**: Neo Geo (el banco del kit), Mega Drive, Amiga (PUAE), Jaguar (Virtual
Jaguar), Atari ST (Hatari) y X68000 (px68k). Las seis tardan lo mismo en
subirla, así que ninguna se queda sin frames por el camino.

**Y tres cosas que salieron por el camino:**

- **«VEL CLEAR».** Al terminar un nivel, el Amiga, el Atari ST y la Jaguar se
  comían las dos primeras letras del mensaje: la barra de vida se repintaba en
  blanco sobre la misma fila y borraba lo que había debajo. El X68000 ya lo
  tenía visto y arreglado; ahora lo están las cuatro.
- **La Jaguar no miraba el alto de los niveles.** El límite estaba escrito en la
  documentación pero no se comprobaba: un nivel alto compilaba tan tranquilo y
  luego se veía partido.
- **`--make` para el X68000** se negaba a llamar a un `make` que habría
  funcionado: buscaba sólo `m68k-elf-gcc` cuando su Makefile acepta también el
  `m68k-linux-gnu-gcc` de Debian y Ubuntu.

## 1.17

**El género comando**, entero. La 1.16 dejó el motor mirando desde arriba; esta
lo convierte en un juego que se puede hacer sin escribir nada:

```bash
./ngplat nuevo micomando --genero comando
```

Salen dos niveles jugables, el héroe dibujado de frente, de espaldas y de lado,
soldados y torretas que te disparan, granadas, cajas de munición y prisioneros,
con su música y sus efectos. Es el tercer género del menú de `ngplat nuevo`.

**Los prisioneros.** Un tipo de bicho nuevo, `prisioneros:`, que es el que le da
carácter al género: se sueltan **tocándolos** (suman puntos y echan a correr),
pero si les disparas mientras están atados **los pierdes** y no suman nada. Es
la única cosa del kit que castiga por apretar el gatillo, y es justo lo que hace
que se mire antes de disparar.

```yaml
prisioneros:
  prisionero:
    sprite: graficos/prisionero.png
    puntos: 500
    velocidad: 1.6
    escape: 100        # frames corriendo antes de perderse de vista
```

Como todo lo demás, son una entidad más de la lista: se dibujan solos en las
seis máquinas y en el preview, y entran en la comprobación de paridad.

**Los niveles se suben.** Los dos del género son altos y estrechos (20x32
casillas, algo más de dos pantallas), se empieza abajo y la base está arriba, y
el camino **tuerce**: los recodos, el río que corta por la mitad y los recintos
de sacos terreros son lo que hace que se juegue, porque un pasillo recto se sube
andando y ya.

**Un bot que sabe subir.** El que comprueba que un nivel se puede terminar solo
sabía andar hacia la derecha y saltar, que en una vista cenital no lleva a
ninguna parte. Ahora hay dos: el de siempre y uno que busca el camino hasta la
meta, sube por él y dispara a lo que se le acerca —sin llevarse por delante a
un preso que tenga en la línea de tiro—. Vale para las pruebas y para el botón
«¿se puede terminar?» del editor, que en cenital ya dice a qué **altura** se
quedó en vez de a qué x.

**La fila de teclas del preview** se ajusta a la vista: en cenital dice ocho
direcciones, disparar y lanzar granada, y deja de hablar de saltar y agacharse.

**Y un límite que estaba escrito pero no se miraba**: la Jaguar dibuja el
escenario en un mapa de bits de 704x256, o sea 16 casillas de alto, igual que el
Amiga. El Amiga lo comprobaba y la Jaguar no, así que un nivel alto compilaba
tan tranquilo y luego se veía partido. Ahora `ngplat comprobar --sistema jaguar`
lo dice antes. Los dos niveles del género comando son de 32 casillas: entran en
Neo Geo, Mega Drive, Atari ST y X68000, y en esas dos máquinas hay que bajarlos
a 16 (o subirles el mapa de bits, que es lo siguiente).

## 1.16

**La vista cenital**: el motor ya sabe mirar el juego desde arriba. Es el
primer paso para hacer juegos al estilo Ikari Warriors o Guerrilla War, que
no son un plataformas con otros dibujos sino otra forma de moverse.

```yaml
juego:
  vista: cenital       # lateral (por defecto) o cenital
```

Con `cenital` no hay gravedad ni suelo: se anda en las **ocho direcciones** (y
las diagonales van a 0,707 para que no sean un 41% más rápidas), se dispara
**hacia donde se mira**, el botón de saltar pasa a ser el de la granada —no hay
nada que saltar— y el mapa es una caja cerrada por sus cuatro lados. Las
escaleras, agacharse y pisar enemigos se apagan solos: ahí no significan nada.

El héroe se dibuja mirando a tres sitios y el motor elige: de espaldas cuando
sube (`arriba`), de frente cuando baja (`abajo`) y de lado el resto. Son dos
ranuras de animación nuevas; quien no las traiga se queda con `correr`.

**Y los enemigos disparan.** Con `dispara:` un enemigo deja de ser un obstáculo
que esquivar y pasa a ser una amenaza a distancia:

```yaml
enemigos:
  soldado:
    dispara:
      sprite: graficos/tiro.png
      velocidad: 2.0
      alcance: 200
      espera: 90       # frames entre tiro y tiro
      dano: 1
```

En vista lateral tira de frente; en cenital te **apunta a ti**, redondeando a
la más cercana de las ocho direcciones. Vale para los dos modos: un plataformas
también gana con enemigos que disparan.

Lo que se comprueba: la vista cenital tiene su propia variante en las pruebas
de paridad C/JS —es el sitio donde más fácil sería que el motor del navegador y
el de las máquinas se separaran— y catorce pruebas nuevas de jugabilidad (que
no hay gravedad, que las diagonales no corren más, que las paredes frenan
arriba y abajo, que no se sale uno del mapa, que el disparo sale hacia donde
miras, que el enemigo respeta su cadencia y su alcance, que su tiro se para en
las paredes y que desde arriba te apunta a ti).

Esto es el motor. El género `comando` —con su héroe de tres vistas, sus
soldados, su granada y su nivel— viene detrás.

## 1.15

**El X68000 toca las muestras a 15,6 kHz, no a 10,4.** El kit venía usando el
modo `$0303` del ADPCM porque una medida antigua decía que la quinta velocidad
—los 15,6 kHz del MSM6258— "no sonaba". La medida estaba mal, y la culpa era
del tono con el que se hizo: **3000 Hz no caben a 3,9 kHz de muestreo** (ahí el
máximo son 1950), así que en los modos lentos lo que se oía era un pliegue y el
quinto se juzgó con la vara equivocada.

Repetida con un tono de 1000 Hz, que cabe en las cinco, la escalera sale
entera y el quinto modo suena como los demás:

| modo | velocidad |
|---|---|
| `$0003` | 3,9 kHz |
| `$0103` | 5,2 kHz |
| `$0203` | 7,8 kHz |
| `$0303` | 10,4 kHz |
| `$0403` | **15,6 kHz** |

Ahora el kit usa `$0403`, que es lo mejor que da esta máquina. Se nota en la
prueba de siempre: con el mismo efecto (un tono puro a 3000 Hz), al saltar la
banda de 3000 Hz sube **1556 veces** sobre el fondo, contra las 892 de cuando
iba a 10,4.

Con esto, la lista de "lo que le falta al X68000" se queda sin sus dos
entradas: el parallax entró en 1.14 y la velocidad del ADPCM, aquí.

## 1.14

**El X68000 ya tiene parallax.** Era lo último que le faltaba a esa máquina, y
llevaba apuntado como "si algún día se averigua cómo enseñar la segunda capa".
Resulta que no era por ahí.

- La sonda anterior barrió los bits del chip de sprites con **el mismo mapa en
  las dos tablas**, así que no había forma de distinguir "solo se ve una capa"
  de "se ven las dos, una encima de otra". Repetida con dibujos distintos y en
  sitios distintos —rojo a la izquierda en una tabla, verde a la derecha en la
  otra— el resultado es concluyente: en las 160 combinaciones de `$EB0808` y
  `$EB0810` **nunca** salen los dos. Su capa se la queda el escenario.
- Pero el X68000 tiene **otra pantalla** que el kit no usaba para nada: la
  gráfica (GVRAM), con su propio scroll por hardware. La misma sonda dice que
  se ve **a la vez** que la capa de fondo y por detrás de ella, y que moviendo
  `$E80018` se desplaza sola. Ahí va el parallax.
- Cuesta **dos registros por frame** y no gasta ni un patrón de la PCG (que son
  192 y hacen falta): la capa se escribe una vez al empezar el nivel, repetida
  hasta llenar los 512 píxeles de la página.

Medido en el emulador, corriendo a la derecha: el suelo se desplaza 67 píxeles
y el cielo 14, o sea el 0,21 del scroll, que es exactamente la `velocidad: 0.2`
de esa capa en el `game.yaml`. Quitar el scroll de la capa tira la prueba.

La pantalla gráfica es una sola página en este modo, así que se dibuja **una
capa por nivel** (la más lejana) y el compilador lo dice cuando el juego trae
más, igual que hace el Amiga en doble plano.

## 1.13

**Música de título y música de jefe.** El kit tenía dos canciones por juego,
una por nivel, y la pantalla de título estaba muda. Ahora hay dos canciones más
que no son de ningún nivel y se dicen por su nombre:

```yaml
sonido:
  titulo: presentacion   # suena mientras espera a que pulses Start
  jefe: acoso            # manda sobre la del nivel mientras el jefe esté vivo
```

Los proyectos nuevos las traen puestas —y **compuestas**: dos por estilo de
dibujo y dos para el género de látigo, seis canciones nuevas en total—, así que
un juego recién creado suena en el título, cambia de música en cuanto aparece
el jefe y vuelve a la del nivel al matarlo.

**Quién decide qué suena ahora es el motor.** Las seis máquinas tenían la misma
línea copiada (`si estoy jugando, la del nivel`), así que cualquier regla nueva
había que escribirla seis veces y acordarse de las seis. Ahora existe
`np_music_now()` —y su gemela `musicaAhora()` en el preview— y las seis se
limitan a mandar el número al chip.

Y las pruebas de emulador ya no exigen que el título esté callado: exigen que
**suene lo que diga el proyecto**. Con `titulo:` tiene que oírse (y se oye:
niveles de 1.000 a 6.000 contra un suelo de silencio de 1.0 en las cuatro
máquinas que escuchan el título) y sin él tiene que estar mudo, que es lo que
sigue pasando con los dos ejemplos del kit.

## 1.12

**El género de látigo trae sus propios bichos.** Hasta ahora los dos géneros
compartían la seta y la mosca —y encima los tres enemigos, jefe incluido,
usaban el **mismo dibujo**—, así que un juego de castillo se veía como el de
plataformas con otro sprite en la mano. Ahora el género de látigo trae los
suyos, cada uno con su hoja:

- **Esqueleto**: patrulla despacio y **aguanta dos latigazos**. Aquí no se pisa
  a nadie, así que dos golpes son acercarse, pegar y salir: es lo que obliga a
  medir la distancia, que es de lo que va este género.
- **Murciélago**: va y viene por el aire a la altura de la cabeza. Agachándote
  te pasa por encima.
- **La muerte**: un encapuchado que te persigue y aguanta cinco latigazos, en
  vez del mismo bicho de siempre a lo grande.

Están dibujados en los **dos estilos**: el de bosque con su paleta y el de
hierro con los seis colores contados del doble plano del Amiga. El género y el
estilo siguen siendo ejes distintos. Y el ejemplo `cueva-de-hierro`, cuyo bicho
volador ya se llamaba murciélago, por fin **parece** un murciélago.

**Un perseguidor ya no se tira por los agujeros.** Al ponerle un jefe
perseguidor al segundo nivel salió un fallo del motor que llevaba ahí desde
siempre: `girar_en_borde` solo lo miraba el que patrulla, así que un
perseguidor seguía al jugador hasta el borde de un agujero y se caía del mapa.
Si el que se caía era el jefe —y matar al jefe es lo que termina ese nivel— el
nivel se quedaba **imposible de terminar**, sin nada en pantalla que lo
explicara. Ahora el perseguidor se planta en el borde y espera ahí; darse la
vuelta como el que patrulla sería dejar de perseguir. Con `girar_en_borde: no`
se sigue tirando, que a veces es lo que quieres.

## 1.11

**El marcador dice qué arma secundaria llevas.** Desde 1.7 un juego puede
llevar varias armas y cambiarlas cogiendo un objeto, pero el marcador seguía
poniendo `AMMO 05`, que no dice si eso son cinco cuchillos o cinco hachas: la
única forma de saberlo era tirar una y mirar qué salía. Ahora en el sitio de
`AMMO` va el nombre corto del arma que llevas puesta, y cambia al cambiarla.

```
KEYS 01/03 DAGA 05          <- llevas el cuchillo
KEYS 01/03 HACHA 05         <- coges el hacha y cambia
```

- Se pone con **`marcador:`** en cada arma de `secundarias:` (cinco letras, las
  que sabe escribir la fuente del marcador). Sin ponerlo salen las cinco
  primeras del nombre del arma, que casi nunca es lo que quieres (`cuchillo`
  sale como `CUCHI`), así que el andamiaje y los ejemplos lo traen puesto.
- Con **una sola** arma se queda como estaba, `AMMO 05`: no hay nada que
  distinguir. Si aun así el juego pone `marcador:`, manda el suyo.
- La cuenta va pegada al nombre en vez de en una columna fija, así el nombre
  más largo (`HACHA 99`) sigue cabiendo en los veinte huecos de la línea junto
  con las llaves.
- Sale en las seis máquinas y en el preview a la vez, porque las seis escriben
  esa línea con la misma función del motor.

**Y la línea de "lo que llevas" ya tiene pruebas.** Era la única del marcador
sin ninguna: se compila el motor con cuatro proyectos (sin arma, con una, con
una que trae nombre y con dos) y se comparan las veinte columnas una a una.

## 1.10

Dos deudas, ninguna función nueva.

**Los ejemplos que van en el ZIP estaban cinco versiones por detrás.** Su héroe
tenía seis poses (sin atacar, sin subir, sin agacharse y sin la de recibir un
golpe), su escenario no traía los tiles de escalera ni de antorcha, y el
`game.yaml` no sabía nada de agacharse ni de llevar más de un arma secundaria.
Compilaban y se jugaban —eso lo comprobaba la batería— pero quien abría el
ejemplo del kit veía el NeoPlat de antes.

- **`bosque-magico`**: héroe de once poses, agacharse, y **dos armas
  secundarias** (el cuchillo de siempre y el hacha, que sube y cae en arco),
  con el objeto que las cambia arriba de una plataforma.
- **`cueva-de-hierro`**: lo mismo en seis colores; sigue cabiendo en el doble
  plano del Amiga (7 colores de 32).

**Las pruebas del navegador que faltaban.** En 1.8 entró la principal en la
batería de siempre; las otras dos —dos jugadores en el preview, y guardar y
recuperar con el servidor detrás— seguían sólo en `make test-navegador`, que es
justo el sitio donde las cosas se quedan desfasadas sin que nadie se entere.
Ahora se ejecutan con las demás, y las dos comprobaciones que contaban
fotogramas a mano se los preguntan al proyecto, así que no vuelven a caducar.

## 1.9

**El botón de acción ya existe en el Amiga y en el Atari ST.** En esas dos
máquinas no estaba leído: el juego se compilaba igual, pero ahí **no se podía
ni atacar ni tirar el arma secundaria**. En las otras cuatro sí (Neo Geo botón
B, Mega Drive C, Jaguar B, X68000 B).

- **Amiga**: el **segundo botón** del joystick pasa a ser el de acción, y el
  disparo se queda con saltar *y* empezar la partida. Así un mando de un solo
  botón sigue sirviendo para todo menos para atacar, y el de dos gana el
  ataque.
- **Atari ST**: el joystick sólo tiene un botón (que salta y empieza), así que
  atacar va por teclado: <kbd>X</kbd> o <kbd>Control</kbd>.
- **En el preview**, la barra de teclas ya dice <kbd>X</kbd> atacar y
  <kbd>↑</kbd>+<kbd>X</kbd> arma secundaria —que era la pregunta que nadie
  podía contestar mirando la pantalla— y <kbd>↓</kbd> ahora dice también
  agacharse.
- Y hay **una tabla de mandos por máquina** en
  [docs/formato.md](docs/formato.md#los-mandos), que no existía.

Comprobado en los emuladores de verdad (PUAE y Hatari) midiendo el sonido del
disparo: al pulsar el botón de acción suena, y con otro botón cualquiera no.
Quitar el mapeo tira las dos pruebas.

## 1.8

**Lo que dibujas en el editor ya sale en el juego.** Era el fallo gordo: el
editor promete "pulsas E, dibujas, pulsas Enter y lo estás jugando", pero el
retoque no entraba en la hoja con la que se pinta la partida hasta darle a
*guardar*. Quien probaba un cambio veía el dibujo de antes y no entendía nada.
Ahora el dibujo entra en cuanto sueltas el ratón; guardar sigue siendo para
escribirlo en el PNG del proyecto.

**El personaje trae el juego de movimientos completo, y todo se toca desde el
editor:**

- **Agacharse en los dos géneros** (antes sólo en el de látigo): quieto,
  correr, saltar, caer, agacharse, atacar y la pose de recibir un golpe.
  Derecha e izquierda son la misma animación espejada, como hacen estas
  máquinas por hardware.
- **Las animaciones se editan en la pestaña dibujos**: las ocho ranuras del
  motor (`quieto`, `correr`, `saltar`, `caer`, `dano`, `atacar`, `subir`,
  `agachado`), con sus fotogramas, su velocidad y si se repiten. Se aplica al
  momento y al guardar entra en el `game.yaml` en una línea, respetando el
  resto del archivo. Antes el editor sólo enseñaba cinco ranuras y no dejaba
  cambiar ninguna.
- **Los ajustes de movimiento que faltaban** en el panel de física: retroceso,
  frames aturdido, velocidad al subir escaleras, alto de la caja agachado y el
  interruptor de agacharse.

Y las pruebas del navegador **entran en la batería de siempre**
(`tests/test_navegador.py`): estaban sólo en `make test-navegador`, nadie las
ejecutaba y se habían quedado desfasadas. Por ahí se coló justo este fallo.

## 1.7

**Varias armas secundarias, y el objeto que las cambia.** Había una y era la
misma toda la partida; en los clásicos el hacha, el agua bendita o la cruz
salen de un candelabro y cambian a lo que llevas.

- `secundarias:` admite **varias armas** con su nombre. Se empieza con la
  primera y se cambia cogiendo un objeto con `efecto: subarma`. `secundaria:`
  (una sola) sigue valiendo igual que antes.
- El arma es **de la partida**, como la munición, y al empezar un nivel se
  vuelve a la primera. Lo que ya está volando **se queda con el arma con la que
  salió**: cambiar de arma no convierte en hacha el cuchillo que va por el aire.
- **`a_la_vez`** limita cuántas puede haber volando: `1` es lo clásico (hasta
  que no cae la anterior no sale otra) y `3` es el "triple" de toda la vida.
  Sin ponerlo salen las que quepan, como hasta ahora.
- El género de látigo trae las dos: el cuchillo de serie (recto, tres a la vez)
  y **el hacha** (en arco, una a la vez, cuesta el doble y hace el doble), que
  está arriba de la escalera del primer nivel. Subir tiene premio.

De paso, un arreglo del empaquetador del X68000: dos dibujos con **los mismos
colores** gastaban dos bloques de paleta de los dieciséis que hay. Ahora los
comparten, igual que en la Neo Geo. El proyecto de ejemplo pasó de 15 bloques a
11, así que vuelve a haber sitio para dibujos nuevos.

## 1.6

**Agacharse.** Faltaba entero: en un juego de látigo uno se agacha para pegar
bajo y para esquivar lo que vuela a la altura de la cabeza, y el kit no lo
tenía en ninguna parte.

Con `agachado: si`, pulsar abajo en el suelo agacha al jugador: no anda y no
salta, pero **sí pega**, y el golpe sale a la altura de la rodilla. Lo que baja
es el **techo** de su caja —los pies se quedan donde están— así que lo que pasa
por encima deja de tocarle.

Esa decisión (bajar el techo en vez de mover al jugador) es la que hace que no
haya que tocar el dibujo en ninguna de las seis máquinas: todas pintan al
jugador en el mismo sitio de siempre y el fotograma de agachado ya viene
dibujado más abajo dentro del cuadro.

Sobre una plataforma de las de atravesar abajo sigue siendo para bajarse, en la
escalera manda la escalera, y al recibir un golpe se levanta. El género de
látigo lo trae puesto; el de plataformas, no, y ahí abajo hace lo de siempre.

## 1.5

**El látigo se ve.** Funcionaba —pegaba, alcanzaba más con cada mejora— pero en
pantalla no salía nada: el golpe era una caja invisible de 26 píxeles y el
héroe ni cambiaba de postura, porque el generador rellena con el fotograma 0
las poses que faltan y faltaban cuatro.

- **El arma es un dibujo**: con `tipo: golpe`, `sprite:` es el látigo, y se
  dibuja pegado al costado del jugador **sólo mientras el golpe hace daño**
  (pasada la `preparacion`), así que lo que se ve es exactamente lo que pega.
  Es una entidad más de la lista, no un caso aparte: por eso lo pintan las seis
  máquinas y el preview sin una línea de código por máquina, y por eso entra en
  el hash de la paridad y se compara frame a frame entre C y JavaScript.
- **La mejora se ve**: un fotograma por nivel del arma, dibujado de lo que mide
  su alcance (24, 36 y 48 px).
- **Cuatro poses nuevas del héroe** en los dos estilos de dibujo: el brazo
  echado atrás mientras dura la preparación, el brazo estirado al pegar, de
  espaldas en la escalera y la de recibir un golpe. Con `bucle: no` en la
  animación de atacar, la segunda pose se queda hasta el final en vez de volver
  a la primera a mitad del latigazo.

Comprobado en el emulador de Mega Drive (Genesis Plus GX) y en el preview: el
látigo sale de la mano, se afina y acaba en la punta dorada. Y en la traza, que
está en pantalla exactamente los nueve frames en los que hace daño.

## 1.4

**El género de látigo deja de sonar como el de plataformas.** Tenía la misma
cancioncilla de dos segundos, la antorcha del punto de control era muda y las
escaleras salían en un rincón del primer nivel y en ningún sitio más.

- **Música propia y mucho más larga**: `castillo` son 16 compases en re menor
  con la sensible do# de la escala menor armónica —tema, respuesta, un puente
  que baja por cromatismos y vuelta al tema—, 10,7 s antes de repetirse contra
  los 2,1 s de antes; `cripta` es la lenta, en la menor, 8,5 s. Las dos pistas
  de cada una duran exactamente lo mismo, así que melodía y bajo vuelven a
  empezar juntos. Las notas se escriben con un compás por línea, que es la
  única forma de contar los tiempos sin perderse.
- La música pasa a ser **cosa del género**, no de la plantilla: el de
  plataformas conserva la suya de cada estilo de dibujo.
- **La antorcha suena** al tocarla (`control:`), que es lo que te dice que ya no
  vuelves al principio del nivel. Y **romper un candelabro suena también en el
  estilo `hierro`**, donde faltaba el evento y era mudo.
- **Escaleras en los dos niveles**: la del segundo sube a la plataforma alta
  del final, donde ahora está la segunda mejora del látigo, así que hay que
  decidir si se pelea con el jefe arriba o abajo.

## 1.3

**Abrir NeoPlat con doble clic ya sirve para algo.** En Windows, hacer doble
clic en `ngplat.exe` abria una ventana negra que se cerraba sola: sin ninguna
orden escrita, el programa soltaba su lista de ordenes y salia, y la consola
desaparecia con ella antes de que diera tiempo a leer nada.

- Sin ordenes y con alguien delante sale un **asistente**: dice que juegos hay
  en la carpeta y ofrece crear uno nuevo, abrir el editor de uno que ya exista
  o compilarlo para su maquina.
- La ventana **espera a que se pulse Enter** antes de cerrarse, tambien cuando
  algo falla, asi que el error se puede leer.
- En una tuberia o dentro de un guion no ha cambiado nada: sigue saliendo la
  ayuda de siempre y no se queda nada esperando una respuesta.

## 1.2

**El Sharp X68000 entra en el kit**, y con todo lo que tienen las otras cinco
máquinas: se ve, se juega, suena y lleva dos mandos. Se portó midiendo el
hardware en el emulador, no copiando documentación, porque la que circula
resultó ser falsa en casi todo lo que importaba
([docs/x68000.md](docs/x68000.md) cuenta qué dijo cada medida).

- **Vídeo**: escenario en la capa de fondo del chip CYNTHIA, actores en
  sprites de 16×16 y el marcador en el plano de texto, a 320×224 como las
  demás. Sin parallax: no se consiguió enseñar las dos capas a la vez.
- **Sonido**: música y efectos por el YM2151 (ocho canales de FM), con las
  16 notas de la melodía reconocidas en el emulador, y muestras digitales por
  el ADPCM del MSM6258.
- **Dos jugadores**: puerto A del 8255 para el primero, puerto B para el
  segundo.
- **Salida**: un ejecutable `.X` de Human68k y un disquete `.xdf` (FAT12 con
  sectores de 1024 bytes) para copiarlo a un disco de sistema.

Además, tres arreglos que salieron por el camino:

- El título del juego salía cortado en el marcador ("A DE HIERRO" en vez de
  "CUEVA DE HIERRO"): la barra de vida en blanco lo borraba.
- El frame iba un 2,4% rápido (259 líneas de temporizado en vez de 266).
- El banco de pruebas no contestaba a `SET_FRAME_TIME_CALLBACK`, y sin eso hay
  cores de libretro cuyo tiempo interno no avanza.

## 0.1

La primera: Neo Geo, Mega Drive, Amiga, Atari Jaguar y Atari ST, el preview
jugable en el navegador y el editor de niveles.
