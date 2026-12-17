// Rincones del decorado: objetos que no forman parte de ningún puzle pero dan vida a cada lugar.
// Las posiciones salen de layout.ts (LAYOUT.detalles); aquí solo van los textos.
type Acciones = Record<string, string>;
interface Detalle { key: string; label: string; actions: Acciones; }
const d = (key: string, label: string, look: string, otros: Acciones = {}): Detalle => ({ key, label, actions: { 'LOOK AT': look, ...otros } });

export const DETALLES: Record<string, Detalle[]> = {
  patio: [
    d('torre_lejos', 'Torre de vigía', 'La torre asoma sobre el tejado. Aún ondea un trapo rojo que algún día fue un pendón.'),
    d('buganvilla', 'Buganvilla', 'Una buganvilla que lleva décadas sin que nadie la pode. Se ha quedado con media pared.', { 'PICK UP': 'Pincha. Y no me hace falta.', 'PULL': 'Si tiro, me traigo el alero entero.' }),
    d('jaula', 'Jaula', 'Una jaula de caña con un canario dentro. Alguien sigue dándole de comer... o eso, o lleva trescientos años cantando.', { 'OPEN': 'Mejor no. Parece contento.', 'TALK TO': 'Pío, pío. No domino el idioma.', 'PICK UP': 'El canario se queda en su casa.' }),
    d('farol', 'Farol', 'Un farol de hierro forjado. De noche se enciende solo, y prefiero no preguntarme cómo.', { 'PICK UP': 'Está demasiado alto.', 'USE': 'No llego.' }),
    d('tinajas', 'Tinajas y macetas', 'Tinajas viejas y geranios que se han asilvestrado.', { 'OPEN': 'Dentro solo hay agua de lluvia y mosquitos.', 'PICK UP': 'No voy a cargar con una maceta.' }),
    d('banco', 'Banco de azulejos', 'Un banco de azulejos con un gato dormido encima. El dueño de la casa, a todos los efectos.', { 'USE': 'El sitio está ocupado y no seré yo quien lo discuta.', 'TALK TO': 'Miau. Me ignora con mucha elegancia.', 'PUSH': 'A un gato dormido no se le molesta. Es una ley.', 'PICK UP': 'Abre un ojo. Lo cierra. He captado el mensaje.' }),
    d('naranjo', 'Naranjo', 'Un naranjo amargo en un macetón de cerámica. Las naranjas que caen nadie las recoge.', { 'PICK UP': 'Son amargas como el pacto del Marqués.', 'PUSH': 'Caen dos naranjas. Ninguna me sirve.' }),
  ],
  biblioteca: [
    d('chimenea', 'Chimenea', 'Una chimenea encendida en una casa abandonada. Apunto: "fuego sin leña, preguntar al fantasma".', { 'USE': 'Me caliento las manos. Algo es algo.', 'PICK UP': 'No pienso meter la mano ahí.', 'PUSH': 'Quema.' }),
    d('escudo', 'Escudo de armas', 'El escudo de los Çela: una luna menguante sobre azur, con dos espadas cruzadas.', { 'PICK UP': 'Está bien clavado.', 'PULL': 'No cede. Y no hay palanca secreta, ya he mirado.' }),
    d('globo', 'Globo terráqueo', 'Un globo terráqueo del XVII. California es una isla y Australia ni está.', { 'PUSH': 'Gira con un chirrido. El dedo me cae en Orán.', 'PICK UP': 'Está demasiado alto.' }),
    d('calavera', 'Calavera', 'Una calavera sobre la estantería. Un "memento mori", muy del gusto de la época.', { 'TALK TO': 'Ser o no ser... No, esa es otra aventura.', 'PICK UP': 'La dejo donde está. Bastantes muertos tiene ya esta casa.' }),
    d('lampara', 'Lámpara de hierro', 'Una lámpara de hierro con cuatro velas que no se consumen.', { 'PICK UP': 'Cuelga a tres metros.', 'PULL': 'No llego ni saltando.' }),
    d('escalera', 'Escalera de mano', 'Una escalera para los estantes altos. Le faltan dos peldaños.', { 'USE': 'Con dos peldaños menos, ni loca.', 'PICK UP': 'Pesa demasiado para ir por ahí con ella.', 'PUSH': 'Se tambalea. Mejor la dejo.' }),
    d('cesto', 'Cesto de pergaminos', 'Un cesto con mapas enrollados: lindes, acequias, olivares. Todo a nombre del Marqués.', { 'PICK UP': 'Con el plano de la finca me basta.', 'OPEN': 'Desenrollo uno. Se deshace por los bordes.' }),
  ],
  aposentos: [
    d('artesonado', 'Artesonado', 'Un artesonado mudéjar con estrellas doradas. Lo único de la casa que no se cae a trozos.'),
    d('reloj', 'Reloj de pie', 'Un reloj de péndulo que sigue andando. Marca las doce menos un minuto... y de ahí no pasa.', { 'OPEN': 'La caja está cerrada con un candado diminuto.', 'USE': 'No sé darle cuerda a un reloj embrujado.', 'PUSH': 'Pesa como un confesionario.' }),
    d('aplique', 'Aplique', 'Un aplique de latón con una vela encendida.', { 'PICK UP': 'Está atornillado a la pared.', 'PULL': 'No, este tampoco abre nada. Qué manía tengo.' }),
    d('mesilla', 'Mesilla', 'Una mesilla con jofaina y aguamanil. El agua está sorprendentemente limpia.', { 'OPEN': 'El cajón está vacío.', 'USE': 'Me refresco la cara. Falta me hacía.' }),
    d('arcon', 'Arcón', 'Un arcón a los pies de la cama, con mantas apolilladas.', { 'OPEN': 'Mantas, polillas y un olor a alcanfor que tumba.', 'PICK UP': 'No me cabe ni en sueños.', 'PUSH': 'No se mueve.' }),
  ],
  almazara: [
    d('ristras', 'Ristras', 'Ristras de ajos y pimientos colgadas de las vigas. Secas como la mojama.', { 'PICK UP': 'No llego. Y contra un espectro, dudo que sirvan.' }),
    d('estante', 'Estante de botellas', 'Botellas y alcuzas. El aceite de dentro es ya una pasta verde.', { 'PICK UP': 'El aceite bueno está en las tinajas.', 'OPEN': 'Huele a rancio a un metro.' }),
    d('aperos', 'Aperos', 'Una hoz, una horca y un rastrillo. Para varear y recoger la aceituna.', { 'PICK UP': 'No voy a pasearme con una hoz. Da mala imagen.', 'USE': 'No hay nada que segar aquí dentro.' }),
    d('cestas', 'Sacos y cestas', 'Cestas de aceitunas que nadie llegó a moler. Ya son piedras.', { 'PICK UP': 'Están duras como perdigones.', 'OPEN': 'El saco está lleno de huesos de aceituna.' }),
    d('balanza', 'Balanza', 'Una balanza en su hornacina. Aquí se pesaba lo que cada familia traía... y lo que el Marqués se quedaba.', { 'USE': 'No tengo nada que pesar.', 'PICK UP': 'Está sujeta con una cadena.' }),
    d('pila', 'Pila de aceite', 'La piedra donde caía el aceite recién prensado. Aún gotea.', { 'USE_candil_ON_pila': 'Aquí apenas hay unas gotas. Mejor en las tinajas.' }),
  ],
  torre: [
    d('pueblo', 'Pueblo', 'Un pueblo blanco en la ladera. Desde aquí se le veía llegar a cualquiera con dos horas de ventaja.'),
    d('ciguena', 'Cigüeña', 'Una cigüeña ha hecho el nido sobre la garita. Me mira como si la intrusa fuera yo.', { 'TALK TO': 'Crotora con el pico. Creo que me ha dicho que me vaya.', 'PICK UP': 'Ni se me ocurre.' }),
    d('campana', 'Campana', 'La campana de rebato. Sin badajo: alguien no quería que volviera a sonar.', { 'PUSH': 'Clonc. Sin badajo, suena a cacerola.', 'PULL': 'No tiene cuerda.' }),
    d('cajas', 'Cajas y sogas', 'Cajas de la guardia. Dentro quedan mechas húmedas y una baraja a la que le faltan los oros.', { 'OPEN': 'Mechas podridas. Nada que hacer.', 'PICK UP': 'Pesan demasiado.', 'PUSH': 'No hay nada debajo.' }),
    d('catalejo', 'Catalejo', 'Un catalejo de latón en su trípode. Apunta al mar.', { 'USE': 'Veo una vela blanca en el horizonte. Y nada más: la lente está rajada.', 'PICK UP': 'Está remachado al trípode.' }),
    d('almenara', 'Almenara', 'El brasero de señales. Con humo de día y con fuego de noche avisaban a toda la costa.', { 'USE': 'No tengo leña.', 'USE_mechero_ON_almenara': 'No hay nada que quemar... de momento.', 'PICK UP': 'Es de hierro colado.' }),
    d('escombros', 'Almena rota', 'Una almena desmochada. Los cascotes siguen donde cayeron.', { 'PICK UP': 'Una piedra más no arregla nada.' }),
  ],
  jardin: [
    d('minarete', 'Alminar', 'Lo que queda del alminar. Después le colgaron una campana y lo llamaron campanario.'),
    d('almendro', 'Almendro', 'Un almendro en flor al otro lado del muro. En la Axarquía florecen en pleno invierno.'),
    d('ventanal', 'Arco cegado', 'Un arco del muro viejo. Por el hueco se ven los cipreses.'),
    d('rosal', 'Rosal', 'Un rosal asilvestrado. Alguien lo plantó con cariño hace mucho.', { 'PICK UP': 'Pincha, y no tengo a quién regalarle una rosa.' }),
    d('banco', 'Banco', 'Un banco de azulejos verdes, a la sombra del muro.', { 'USE': 'No hay tiempo para sentarse.' }),
    d('capitel', 'Capitel', 'Un capitel califal tirado en la hierba. En un museo tendría vitrina y alarma.', { 'PICK UP': 'Pesa cien kilos. Y es patrimonio.', 'PUSH': 'No se mueve ni un dedo.' }),
    d('tumbas', 'Estelas', 'Dos estelas funerarias sin nombre. Los nombres que el Marqués quiso borrar, supongo.', { 'PUSH': 'Dejemos a los muertos en paz.', 'TALK TO': 'Descansad. Estoy en ello.' }),
  ],
  pozo: [
    d('raices', 'Raíces', 'Raíces del olivo. Han bajado hasta aquí buscando un agua que ya no hay.', { 'PULL': 'Están más agarradas que yo a la beca.' }),
    d('mano', 'Mano de Fátima', 'Una mano de Fátima tallada en un sillar. Protegía el agua del mal de ojo.', { 'PUSH': 'Es un relieve, no un botón.', 'PICK UP': 'Forma parte del muro.' }),
    d('cubo', 'Cubo roto', 'El cubo del pozo, desfondado.', { 'PICK UP': 'Un cubo sin fondo es un aro con pretensiones.' }),
    d('huesos', 'Huesos', 'Huesos. De cabra, quiero pensar.', { 'PICK UP': 'No, gracias.', 'TALK TO': 'No contesta. Mejor así.' }),
    d('charco', 'Charco', 'Un charco donde gotea el muro. Es toda el agua que le queda al pozo.', { 'USE': 'No pienso beber de ahí.' }),
  ],
  cripta: [
    d('oculo', 'Óculo', 'Un óculo con una vidriera de luna. La luz cae justo sobre el sarcófago, sea la hora que sea.'),
    d('osario', 'Osario', 'Una hilera de calaveras. Once. Las he contado dos veces.', { 'PICK UP': 'Ni hablar.', 'TALK TO': 'Buenas noches a todos.' }),
    d('antorcha', 'Antorcha', 'Una antorcha encendida. Como la chimenea y las velas: aquí el fuego no pide permiso.', { 'PICK UP': 'Está encajada en su argolla.' }),
    d('urna', 'Urna', 'Una urna funeraria con una inscripción: "Perdonad".', { 'OPEN': 'No. Hay cosas que una historiadora no hace.', 'PICK UP': 'Se queda en su nicho.' }),
    d('candelabro', 'Candelabro', 'Un candelabro de bronce más alto que yo.', { 'PICK UP': 'Pesa demasiado.', 'PUSH': 'Se tambalea y la llama ni tiembla.' }),
    d('pebetero', 'Pebetero', 'Un pebetero del que sube un hilo de incienso. Huele a iglesia cerrada.', { 'PICK UP': 'Quema.', 'USE': 'No tengo incienso que echarle.' }),
    d('charco', 'Charco', 'Una gotera del jardín. Tres siglos goteando en la misma losa.'),
  ],
};
