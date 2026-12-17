// ════════════════════════════════════════════════════════════════════════
//  EL MISTERIO DE LA ALQUERÍA PERDIDA: escenas, objetos y puzles
//  Fondos pintados (public/assets/backgrounds); las coordenadas son píxeles de 800x450.
// ════════════════════════════════════════════════════════════════════════
import { Hotspot } from '../engine/Hotspot';
import { Scene } from '../engine/Scene';
import { DialogueTree, HotspotActionContext as Ctx, HotspotConfig } from '../types';
import { ITEMS, SCENE_NAMES } from './story';

type R4 = [number, number, number, number];
type Acc = Record<string, string | ((c: Ctx) => void)>;
const ORDEN = ['granada', 'luna', 'olivo', 'estrella'];
const NOCTURNAS = ['patio', 'biblioteca', 'jardin', 'almazara', 'torre'];

export function createScenes(
  gs: Record<string, any>,
  onSceneEnter?: (sceneId: string) => void,
  _activeChar: string = 'Isabel'
): Record<string, Scene> {
  const scenes: Record<string, Scene> = {};
  const bg = (room: string) => `${room}${gs.noche && NOCTURNAS.includes(room) ? '_noche' : ''}.jpg`;
  const refresh = () => { for (const s of Object.values(scenes)) s.setBackground(bg(s.id.toLowerCase())); };

  const mk = (room: string, music: string, steps: string): Scene => {
    const id = room.toUpperCase();
    const s = new Scene(id, SCENE_NAMES[id], bg(room), `${room}_bm.png`, [0.9, 1.0], [380, 447], [], music);
    s.stepSoundKey = steps; s.onEnter = () => onSceneEnter?.(id); s.setGameState(gs); scenes[id] = s;
    return s;
  };
  /** Zona del decorado pintado */
  const zone = (s: Scene, name: string, label: string, r: R4, at: [number, number], actions: Acc, cfg: Partial<HotspotConfig> = {}) =>
    s.addHotspot(new Hotspot({ name, label, x: r[0], y: r[1], width: r[2] - r[0], height: r[3] - r[1], walkTo: { x: at[0], y: at[1] }, primaryVerb: 'LOOK AT', actions, ...cfg }));
  /** Objeto con gráfico propio superpuesto al fondo (x centro, y base) */
  const spr = (s: Scene, name: string, label: string, file: string, x: number, y: number, scale: number, at: [number, number], actions: Acc, cfg: Partial<HotspotConfig> = {}) =>
    s.addHotspot(new Hotspot({ name, label, imageFile: file, x, y, scale, walkTo: { x: at[0], y: at[1] }, primaryVerb: 'LOOK AT', actions, ...cfg }));
  const exit = (s: Scene, to: string, r: R4, walk: [number, number], spawn: [number, number], flag?: string) =>
    s.addExit({ x: r[0], y: r[1], width: r[2] - r[0], height: r[3] - r[1] }, to, { x: spawn[0], y: spawn[1] }, 'FADE', flag, { x: walk[0], y: walk[1] });
  const take = (flag: string, itemId: string, text: string) => (c: Ctx) => { c.playSound('coger.ogg'); c.setFlag(flag, true); c.addItem(ITEMS[itemId]); c.showText(text); };
  const noche = (c: Ctx) => !!c.gameState.noche;

  // ══════════ PATIO ══════════
  const patio = mk('patio', 'ambiente.ogg', 'step.ogg');
  exit(patio, 'BIBLIOTECA', [138, 187, 212, 396], [198, 386], [70, 436]);
  exit(patio, 'TORRE', [334, 100, 515, 384], [425, 380], [730, 426]);
  exit(patio, 'JARDIN', [770, 422, 800, 450], [786, 436], [60, 432]);
  patio.addAmbient({ imageFile: 'pajaro.png', numFrames: 4, animSpeed: 160, x: 330, y: 190, scale: 1, moveTo: { x: 520, y: 150 }, moveSpeed: 26, hideFlag: 'noche' });
  zone(patio, 'buganvilla', 'Buganvilla', [0, 0, 250, 150], [230, 400], { 'LOOK AT': 'Una buganvilla que lleva décadas sin que nadie la pode. Se ha quedado con media pared.', 'PICK UP': 'Pincha. Y no me hace falta.', 'PULL': 'Si tiro, me traigo el muro entero.' });
  zone(patio, 'naranjo', 'Naranjo', [470, 0, 800, 130], [640, 430], { 'LOOK AT': 'Un naranjo amargo cargado de fruta. Nadie la recoge desde hace siglos.', 'PICK UP': 'Son amargas como el pacto del Marqués.', 'PUSH': 'El tronco es más viejo que la casa.' });
  zone(patio, 'farol', 'Farol', [98, 60, 148, 166], [230, 400], { 'LOOK AT': 'Un farol de hierro calado. Está encendido, y prefiero no preguntarme quién lo enciende.', 'PICK UP': 'Está demasiado alto.', 'USE': 'No llego.' });
  zone(patio, 'macetas', 'Macetas', [199, 300, 278, 376], [240, 392], { 'LOOK AT': 'Tinajas con geranios asilvestrados.', 'PICK UP': 'No voy a cargar con una maceta.', 'OPEN': 'Dentro solo hay tierra y raíces.' });
  zone(patio, 'banco', 'Banco de azulejos', [20, 300, 136, 406], [170, 420], { 'LOOK AT': (c: Ctx) => c.showText(noche(c) ? 'El banco de azulejos. La luna hace brillar el mosaico del respaldo.' : 'Un banco de azulejos con una estrella de lacería. Aquí rezaba la abuela del Marqués, según el diario.'), 'USE': 'No hay tiempo para sentarse.', 'PUSH': 'Es de obra. No se mueve.' });
  zone(patio, 'mosaico', 'Mosaico', [28, 156, 136, 300], [170, 420], { 'LOOK AT': 'Una estrella de lacería en azul y oro. De día no veo nada raro en ella.', 'PUSH': 'Los azulejos están firmes.', 'PICK UP': 'Ni hablar. Esto es patrimonio.' }, { flagName: 'noche' });
  const azTxt: Record<string, string> = { granada: 'la granada', luna: 'la luna', olivo: 'el olivo', estrella: 'la estrella' };
  const azPos: Record<string, [number, number]> = { luna: [66, 236], granada: [110, 236], estrella: [66, 280], olivo: [110, 280] };
  for (const g of ORDEN) spr(patio, `az_${g}`, `Azulejo (${g})`, `az_${g}.png`, azPos[g][0], azPos[g][1], 1, [170, 420], {
    'LOOK AT': `La luz de la luna hace brillar un azulejo que de día no se distingue: ${azTxt[g]}.`,
    'PICK UP': 'Está bien agarrado. Pero cede un poco si lo aprieto.',
    'PUSH': (c: Ctx) => {
      if (g === ORDEN[c.gameState.az_paso || 0]) {
        const paso = (c.gameState.az_paso || 0) + 1;
        c.setFlag('az_paso', paso); c.playSound('coger.ogg');
        if (paso === ORDEN.length) { c.playSound('mecanismo.ogg'); c.setFlag('panel_abierto', true); c.showText('Los cuatro azulejos se hunden... ¡y el respaldo del banco se abre! Hay un hueco con un pergamino.'); }
        else c.showText(`Pulso ${azTxt[g]}. Se hunde con un chasquido.`);
      } else { c.setFlag('az_paso', 0); c.playSound('step_wood.ogg'); c.showText('Clac... y todos vuelven a su sitio. Ese no era el orden.'); }
    }
  }, { primaryVerb: 'PUSH', showFlag: 'noche', flagName: 'panel_abierto' });
  spr(patio, 'hueco', 'Hueco secreto', 'hueco.png', 88, 284, 1, [170, 420], { 'LOOK AT': 'El escondite del Marqués. Tres siglos sin que nadie lo abriera.' }, { showFlag: 'panel_abierto' });
  spr(patio, 'pacto', 'Pergamino', 'pacto.png', 88, 268, 1.6, [170, 420], {
    'LOOK AT': 'Un pergamino con el sello de los Çela.',
    'PICK UP': take('pacto_cogido', 'pacto', 'El pacto del Marqués. Juró que estas tierras no tenían dueño... ¿Y los que las labraron?')
  }, { primaryVerb: 'PICK UP', showFlag: 'panel_abierto', flagName: 'pacto_cogido' });
  zone(patio, 'pozo', 'Pozo', [586, 150, 752, 412], [560, 420], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.barra_cogida ? 'Ya saqué lo que escondía.' : c.gameState.pozo_visto ? 'En el fondo brilla una barra de hierro. Necesito algo para engancharla.' : 'Un pozo con su brocal y su polea. Me asomo... y no se ve el fondo.'),
    'USE': (c: Ctx) => c.showText(c.gameState.barra_cogida ? 'No queda nada ahí abajo.' : 'Tiro de la soga y se me deshace en la mano. Está podrida.'),
    'PULL': 'La soga está podrida. No aguanta ni el cubo.',
    'OPEN': 'No tiene tapa.',
    'USE_candil_ON_pozo': 'Apagado no alumbra nada.', 'USE_candil_aceite_ON_pozo': 'Habrá que encenderlo primero.',
    'USE_mechero_ON_pozo': 'La llama no llega ni a la mitad.',
    'USE_candil_encendido_ON_pozo': (c: Ctx) => { c.setFlag('pozo_visto', true); c.playSound('coger.ogg'); c.showText('Descuelgo el candil con cuidado... ¡Ahí! Entre el cieno brilla una barra de hierro. Alguien la tiró para que nadie la usara.'); },
    'USE_cuerda_ON_pozo': (c: Ctx) => {
      if (c.gameState.barra_cogida) { c.showText('Ya no hay nada que pescar.'); return; }
      if (!c.gameState.pozo_visto) { c.showText('¿Y qué pesco, si no veo el fondo? Antes necesito luz.'); return; }
      c.playSound('medal.ogg'); c.setFlag('barra_cogida', true); c.addItem(ITEMS.barra);
      c.showText('Hago un lazo, lo dejo caer... ¡y la engancho a la tercera! Una barra de hierro, larga y pesada.');
    }
  }, { primaryVerb: 'LOOK AT' });

  // ══════════ BIBLIOTECA ══════════
  const bib = mk('biblioteca', 'ambiente.ogg', 'step_rug.ogg');
  exit(bib, 'PATIO', [0, 395, 28, 450], [14, 438], [252, 402]);
  bib.addAmbient({ imageFile: 'polvo.png', numFrames: 6, animSpeed: 260, x: 110, y: 400, scale: 1, hideFlag: 'noche' });
  zone(bib, 'ventanales', 'Ventanales', [20, 10, 210, 295], [110, 420], { 'LOOK AT': (c: Ctx) => c.showText(noche(c) ? 'La luna entra por las celosías y dibuja estrellas en el suelo.' : 'Celosías de lacería. El sol de la tarde las dibuja en el suelo.'), 'OPEN': 'Son fijas.', 'PUSH': 'Llevan siglos aguantando. No seré yo.' });
  zone(bib, 'estanteria', 'Estantería', [447, 0, 800, 284], [520, 432], { 'LOOK AT': 'Tratados de agricultura, pleitos de lindes, crónicas de la conquista de Málaga... Falta un tomo: alguien lo arrancó.', 'PICK UP': 'Si toco uno, se deshace.', 'PUSH': 'No hay pasadizo detrás. Lo he comprobado.' });
  zone(bib, 'farol', 'Farol', [470, 0, 520, 96], [500, 432], { 'LOOK AT': 'Un farol morisco colgado del techo. Otro que arde sin que nadie lo cuide.', 'PICK UP': 'No llego.' });
  zone(bib, 'jarron', 'Jarrón', [540, 132, 580, 192], [540, 432], { 'LOOK AT': 'Un jarrón de loza azul. De Fajalauza, diría.', 'PICK UP': 'Como se me caiga, me retiran la beca.' });
  zone(bib, 'sillon', 'Sillón', [386, 196, 486, 316], [560, 432], { 'LOOK AT': 'El sillón del Marqués, tapizado en damasco rojo.', 'USE': 'No me siento en el sitio de un muerto que no descansa.', 'PUSH': 'Pesa como un trono.' });
  zone(bib, 'escritorio', 'Escritorio', [172, 300, 565, 428], [370, 436], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.plano_cogido ? 'Plumas, lacre y papeles en blanco.' : 'El escritorio del Marqués. Entre los papeles asoma un plano de la finca.'),
    'OPEN': 'Los cajones están atrancados por la humedad.',
    'PICK UP': (c: Ctx) => { if (c.gameState.plano_cogido) { c.showText('No queda nada útil.'); return; } take('plano_cogido', 'mapa', 'Un plano de la alquería. Con esto me muevo rápido (úsalo desde el inventario).')(c); },
    'USE': (c: Ctx) => { if (c.gameState.plano_cogido) { c.showText('No queda nada útil.'); return; } take('plano_cogido', 'mapa', 'Rebusco entre los papeles... Un plano de la alquería. Me lo llevo.')(c); }
  });
  zone(bib, 'esfera', 'Esfera armilar', [246, 172, 316, 300], [300, 436], { 'LOOK AT': 'Una esfera armilar de sobremesa. Hermana pequeña de la que debe de haber en la torre.', 'PUSH': 'Los aros giran. Marca un cielo de hace trescientos años.', 'PICK UP': 'Está atornillada al escritorio.' });
  zone(bib, 'vela', 'Vela', [326, 216, 358, 300], [340, 436], { 'LOOK AT': 'Una vela encendida que no gotea ni mengua.', 'PICK UP': 'Algo me dice que no debo apagarla.', 'USE_candil_aceite_ON_vela': 'Podría, pero tengo mi mechero.' });
  const leer = (c: Ctx) => {
    if (c.gameState.frag1_cogido) { c.showText('El resto son cuentas de aceite. Un marqués muy ordenado.'); return; }
    take('frag1_cogido', 'fragmento1', 'El diario del Marqués, abierto por una hoja suelta: "...tras el pendón de mi casa guardo la llave". Me la llevo.')(c);
  };
  zone(bib, 'diario', 'Libro abierto', [342, 276, 450, 318], [400, 436], { 'LOOK AT': leer, 'PICK UP': leer, 'OPEN': leer, 'USE': leer });
  zone(bib, 'pendon', 'Pendón', [324, 0, 426, 202], [370, 436], {
    'LOOK AT': 'El pendón de los Çela: un águila negra sobre gules. Cuelga un poco torcido.',
    'PUSH': 'Se balancea. Detrás hay algo que tintinea.',
    'PICK UP': 'Está cosido a la barra. Pero puedo tirar de él.',
    'OPEN': 'No se abre. Quizá si lo aparto...',
    'PULL': (c: Ctx) => {
      if (c.gameState.llave_cogida) { c.showText('Detrás ya no hay nada.'); return; }
      c.playSound('puerta.ogg'); take('llave_cogida', 'llave', 'Aparto el pendón... ¡Una llave colgada de un clavo! Tiene una luna grabada.')(c);
    }
  });
  zone(bib, 'cofre', 'Cofre', [611, 284, 800, 420], [600, 438], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.cofre_abierto ? 'Vacío. Ya tengo lo que guardaba.' : 'Un cofre herrado. La cerradura tiene una luna grabada.'),
    'OPEN': (c: Ctx) => c.showText(c.gameState.cofre_abierto ? 'Ya lo abrí.' : 'Cerrado con llave.'),
    'PUSH': 'Pesa como un muerto.', 'PICK UP': 'Ni entre cuatro.',
    'USE_llave_ON_cofre': (c: Ctx) => {
      c.playSound('puerta.ogg'); c.setFlag('cofre_abierto', true); c.deleteItem('llave'); c.addItem(ITEMS.alidada); c.addItem(ITEMS.fragmento2);
      c.showText('¡Clac! Dentro hay una regla de bronce con dos mirillas y otra hoja del diario.');
    }
  }, { primaryVerb: 'OPEN' });

  // ══════════ JARDÍN ══════════
  const jar = mk('jardin', 'ambiente.ogg', 'step_grass.ogg');
  exit(jar, 'PATIO', [0, 404, 26, 450], [12, 432], [730, 436]);
  exit(jar, 'ALMAZARA', [774, 404, 800, 450], [788, 432], [690, 438]);
  jar.addAmbient({ imageFile: 'pajaro.png', numFrames: 4, animSpeed: 160, x: -20, y: 40, scale: 1, moveTo: { x: 820, y: 70 }, moveSpeed: 70, hideFlag: 'noche' });
  jar.addAmbient({ imageFile: 'luciernagas.png', numFrames: 6, animSpeed: 420, x: 250, y: 440, scale: 1, showFlag: 'noche' });
  jar.addAmbient({ imageFile: 'luciernagas.png', numFrames: 6, animSpeed: 500, x: 620, y: 330, scale: 1, showFlag: 'noche' });
  zone(jar, 'olivo', 'Olivo viejo', [0, 0, 150, 280], [90, 420], { 'LOOK AT': 'Un olivo milenario. Estaba aquí antes que el Marqués, y seguirá cuando no quede ni su nombre.', 'PUSH': 'Lleva mil años sin moverse.', 'PICK UP': 'Las aceitunas están verdes.' });
  zone(jar, 'ruinas', 'Ruinas', [400, 20, 720, 130], [520, 400], { 'LOOK AT': 'Los arcos de la antigua mezquita de la alquería. Debajo, según el plano, está la cripta de los Çela.' });
  zone(jar, 'rosales', 'Rosales', [609, 150, 800, 316], [700, 420], { 'LOOK AT': 'Rosales asilvestrados. Alguien los plantó con cariño hace mucho.', 'PICK UP': 'Pinchan, y no tengo a quién regalarle una rosa.' });
  zone(jar, 'tinaja', 'Tinaja', [142, 268, 206, 380], [200, 400], { 'LOOK AT': 'Una tinaja vacía con una lagartija dentro.', 'OPEN': 'No tiene tapa.', 'PICK UP': 'Pesa más que yo.' });
  zone(jar, 'banco_d', 'Banco de piedra', [673, 316, 800, 402], [680, 420], { 'LOOK AT': 'Un banco de piedra labrada.', 'USE': 'No hay tiempo para sentarse.' });
  zone(jar, 'banco_i', 'Banco de piedra', [29, 316, 172, 402], [170, 420], { 'LOOK AT': (c: Ctx) => c.showText(c.gameState.candil_cogido ? 'Un banco de piedra labrada.' : 'Un banco de piedra. Alguien dejó un candil encima.'), 'USE': 'No hay tiempo para sentarse.' });
  spr(jar, 'candil', 'Candil', 'candil.png', 96, 322, 2.2, [170, 420], { 'LOOK AT': 'Un candil de latón, olvidado en el banco.', 'PICK UP': take('candil_cogido', 'candil', 'Un candil. Seco, pero entero. Me lo llevo.') }, { primaryVerb: 'PICK UP', flagName: 'candil_cogido' });
  const bajar = (c: Ctx) => c.goTo('CRIPTA', { x: 400, y: 432 });
  zone(jar, 'fuente', 'Fuente de cinco caños', [212, 60, 634, 378], [420, 392], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.prensa_activada ? 'Los caños se han secado y el panel central se ha hundido. Hay una escalera.' : 'La fuente de los cinco caños. Tras el mosaico suena hueco... y unas cadenas se pierden bajo tierra hacia la almazara.'),
    'USE': (c: Ctx) => c.gameState.prensa_activada ? bajar(c) : c.showText('El agua está helada.'),
    'PUSH': (c: Ctx) => c.showText(c.gameState.prensa_activada ? 'Ya está abierto.' : 'El panel no cede. Algo lo sujeta desde dentro.'),
    'OPEN': (c: Ctx) => c.gameState.prensa_activada ? bajar(c) : c.showText('A mano no hay manera. Algo lo mueve desde otro sitio.'),
    'PICK UP': 'No tengo dónde llevar agua.',
    'USE_candil_ON_fuente': 'El candil quiere aceite, no agua.'
  });
  spr(jar, 'pasadizo', 'Pasadizo', 'pasadizo.png', 420, 302, 1, [420, 392], { 'LOOK AT': 'Una escalera baja a la oscuridad. Huele a cera y a piedra mojada.', 'USE': bajar, 'OPEN': bajar, 'WALK': bajar }, { primaryVerb: 'USE', showFlag: 'prensa_activada' });

  // ══════════ ALMAZARA ══════════
  const alm = mk('almazara', 'ambiente.ogg', 'step.ogg');
  exit(alm, 'JARDIN', [772, 428, 800, 450], [786, 438], [740, 432]);
  alm.addAmbient({ imageFile: 'polvo.png', numFrames: 6, animSpeed: 260, x: 330, y: 330, scale: 1, hideFlag: 'noche' });
  zone(alm, 'ventana', 'Ventana', [50, 24, 140, 116], [250, 410], { 'LOOK AT': (c: Ctx) => c.showText(noche(c) ? 'Por la reja entra la luna.' : 'La última luz de la tarde entra por la reja.') });
  zone(alm, 'molino', 'Molino de piedra', [36, 100, 334, 378], [300, 410], { 'LOOK AT': 'La muela que trituraba la aceituna. Tiene musgo, pero gira.', 'PUSH': 'Haría falta una mula.', 'USE': 'Sin mula y sin paciencia, poco voy a moler.' });
  zone(alm, 'cestas', 'Cestas de aceitunas', [0, 322, 200, 445], [240, 430], { 'LOOK AT': 'Cestas de aceitunas recién cogidas. ¿Recién? Aquí el tiempo hace lo que quiere.', 'PICK UP': 'No tengo hambre de aceitunas crudas.' });
  zone(alm, 'capachos', 'Cestas', [371, 268, 474, 362], [420, 400], { 'LOOK AT': 'Más aceituna esperando turno en la prensa.', 'PICK UP': 'Pesan demasiado.' });
  zone(alm, 'cuerdas', 'Cuerdas', [414, 130, 492, 246], [440, 400], {
    'LOOK AT': 'Rollos de cuerda de esparto colgados de un gancho.',
    'PICK UP': (c: Ctx) => { if (c.gameState.cuerda_cogida) { c.showText('Con una me basta.'); return; } take('cuerda_cogida', 'cuerda', 'Descuelgo un rollo de cuerda. Larga y fuerte.')(c); }
  }, { primaryVerb: 'PICK UP' });
  const piezas = (c: Ctx) => !!(c.gameState.barra_puesta && c.gameState.trinquete_puesto);
  const prensar = (c: Ctx) => {
    if (c.gameState.prensa_activada) { c.showText('Ya hizo su trabajo.'); return; }
    if (!piezas(c)) { c.playSound('step_wood.ogg'); c.showText(c.gameState.barra_puesta ? 'Giro la barra, pero el husillo se vuelve atrás. Falta el trinquete que lo sujete.' : 'El husillo no se mueve a mano. Le falta la barra para girarlo.'); return; }
    c.playSound('mecanismo.ogg'); c.setFlag('prensa_activada', true);
    c.showText('Empujo la barra... El husillo baja, las cadenas se tensan bajo el suelo y fuera, en el jardín, la fuente deja de sonar.');
  };
  zone(alm, 'prensa', 'Prensa de viga', [471, 0, 772, 372], [560, 412], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.prensa_activada ? 'La viga ha bajado del todo.' : piezas(c) ? 'La prensa está completa. Solo falta empujar la barra.' : c.gameState.barra_puesta ? 'La barra está en su sitio. Falta el trinquete que impide que el husillo se vuelva.' : c.gameState.trinquete_puesto ? 'El trinquete está puesto. Falta la barra para girar el husillo.' : 'Una prensa de viga y husillo. Le faltan la barra y el trinquete. Unas cadenas bajan del contrapeso y se pierden bajo el suelo, hacia el jardín.'),
    'USE': prensar, 'PUSH': prensar, 'PULL': prensar,
    'USE_barra_ON_prensa': (c: Ctx) => { c.deleteItem('barra'); c.setFlag('barra_puesta', true); c.playSound('medal.ogg'); c.showText('Encajo la barra en el ojo del husillo. Entra justa.'); },
    'USE_trinquete_ON_prensa': (c: Ctx) => { c.deleteItem('trinquete'); c.setFlag('trinquete_puesto', true); c.playSound('medal.ogg'); c.showText('El trinquete encaja en su eje con un clic.'); },
  });
  zone(alm, 'tinaja', 'Tinaja de aceite', [586, 296, 662, 386], [600, 412], {
    'LOOK AT': 'La tinaja donde cae el aceite de la prensa. Está medio llena, verde y espesa.',
    'PICK UP': 'Pesa demasiado. Pero puedo llenar algo en ella.',
    'OPEN': 'Ya está destapada.',
    'USE_candil_ON_tinaja': (c: Ctx) => { c.deleteItem('candil'); c.addItem(ITEMS.candil_aceite); c.playSound('coger.ogg'); c.showText('Lleno el candil de aceite. Huele a aceituna recién molida.'); },
    'USE_candil_aceite_ON_tinaja': 'Ya está lleno.', 'USE_candil_encendido_ON_tinaja': 'Ya está lleno y encendido.'
  });

  // ══════════ TORRE ══════════
  const torre = mk('torre', 'ambiente.ogg', 'step.ogg');
  exit(torre, 'PATIO', [774, 394, 800, 450], [788, 424], [425, 414]);
  torre.addAmbient({ imageFile: 'murcielago.png', numFrames: 4, animSpeed: 90, x: 820, y: 90, scale: 1, moveTo: { x: -20, y: 130 }, moveSpeed: 130, showFlag: 'noche' });
  torre.addAmbient({ imageFile: 'pajaro.png', numFrames: 4, animSpeed: 160, x: -20, y: 120, scale: 1, moveTo: { x: 820, y: 80 }, moveSpeed: 60, hideFlag: 'noche' });
  zone(torre, 'cielo', 'Cielo', [300, 20, 660, 180], [480, 410], { 'LOOK AT': (c: Ctx) => c.showText(noche(c) ? 'Noche cerrada y luna menguante. Como en el escudo de la casa.' : 'Atardece. La luna ya asoma, pero aún no es su hora.') });
  zone(torre, 'pueblo', 'Pueblo', [490, 180, 600, 236], [520, 400], { 'LOOK AT': 'Un pueblo blanco en la ladera. Desde aquí se le veía llegar a cualquiera con dos horas de ventaja.' });
  zone(torre, 'almenas', 'Almenas', [290, 236, 660, 380], [470, 398], { 'LOOK AT': 'Almenas desmochadas. Mil años de viento de levante.', 'PUSH': 'Mejor no me apoyo.' });
  zone(torre, 'torreon', 'Torreón', [620, 0, 800, 380], [700, 400], { 'LOOK AT': 'El torreón de la escalera, comido por la hiedra.', 'OPEN': 'Por ahí he subido.' });
  zone(torre, 'farol', 'Farol', [56, 208, 120, 322], [300, 430], { 'LOOK AT': 'Un farol encendido a los pies de la esfera. Para leer las estrellas hacía falta luz.', 'PICK UP': 'Está sujeto con una cadena.' });
  zone(torre, 'esfera', 'Esfera armilar', [140, 90, 296, 414], [320, 430], {
    'LOOK AT': (c: Ctx) => c.showText(noche(c) ? 'La alidada apunta a la luna. No pienso tocarla.' : 'Una esfera armilar enorme, de bronce dorado. Le falta la alidada, la regla con la que se apunta a los astros.'),
    'PUSH': (c: Ctx) => c.showText(noche(c) ? 'Así está bien.' : 'Los aros giran, pero sin alidada no apunta a nada.'),
    'USE': 'Sin su alidada es un adorno muy caro.',
    'PICK UP': 'Pesa más que el pedestal.',
    'USE_alidada_ON_esfera': (c: Ctx) => {
      c.deleteItem('alidada'); c.playSound('espectro.ogg'); c.setFlag('noche', true); refresh();
      c.showText('Encajo la alidada y la apunto a la luna... Los aros giran solos y el cielo con ellos. ¡Ha caído la noche sobre la alquería!');
    }
  });
  spr(torre, 'trinquete', 'Rueda dentada', 'engranaje.png', 540, 398, 2.2, [540, 410], {
    'LOOK AT': 'Una rueda dentada de bronce, medio escondida al pie de la almena. ¿Qué hace aquí arriba?',
    'PICK UP': take('trinquete_cogido', 'trinquete', 'Un trinquete. Alguien lo subió hasta aquí para que la prensa no volviera a funcionar.')
  }, { primaryVerb: 'PICK UP', flagName: 'trinquete_cogido' });

  // ══════════ CRIPTA ══════════
  const cri = mk('cripta', 'cripta.ogg', 'step.ogg');
  exit(cri, 'JARDIN', [418, 300, 502, 402], [460, 398], [420, 396]);
  cri.addAmbient({ imageFile: 'murcielago.png', numFrames: 4, animSpeed: 90, x: 820, y: 60, scale: 1, moveTo: { x: -20, y: 100 }, moveSpeed: 150 });
  zone(cri, 'luz', 'Rayo de luz', [540, 0, 700, 200], [560, 410], { 'LOOK AT': 'Un rayo de luna cae justo sobre el sarcófago. Viene de una grieta que da al jardín.' });
  zone(cri, 'escudo', 'Escudo', [216, 56, 310, 176], [270, 400], { 'LOOK AT': 'El escudo de los Çela bajo una corona de marqués. Lo compraron con una mentira.', 'PUSH': 'Es un relieve.' });
  zone(cri, 'candelabros', 'Candelabro', [14, 220, 96, 445], [120, 430], { 'LOOK AT': 'Un candelabro de bronce más alto que yo. Las velas ni se consumen ni gotean.', 'PICK UP': 'Pesa demasiado.', 'PUSH': 'Se tambalea y las llamas ni tiemblan.' });
  zone(cri, 'altar', 'Altar', [152, 196, 386, 380], [270, 400], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.juego_completado ? 'El Libro del Repartimiento, por fin a la vista de todos.' : 'Un altar con un libro abierto entre velas: la genealogía de los Çela. Cada página es un "desde siempre" que nunca fue verdad.'),
    'PICK UP': 'Ese libro no lo quiero ni regalado.',
    'USE': 'No he venido a rezar.',
    'USE_pacto_ON_altar': 'No. Esto no merece un altar.',
    'USE_libro_ON_altar': (c: Ctx) => {
      if (!c.gameState.pacto_entregado) { c.playSound('espectro.ogg'); c.showText('El Espectro me cierra el paso. Mientras exista el pacto, no dejará que nadie cambie su libro por el verdadero.'); return; }
      c.deleteItem('libro'); c.playSound('medal.ogg'); c.setFlag('juego_completado', true);
    }
  });
  const abrir = (c: Ctx) => {
    if (c.gameState.sarcofago_abierto) { if (!c.gameState.libro_cogido) take('libro_cogido', 'libro', 'El Libro del Repartimiento. Esto vale más que todo el oro de los Çela.')(c); else c.showText('Dentro ya no queda nada.'); return; }
    c.playSound('mecanismo.ogg'); c.setFlag('sarcofago_abierto', true); setTimeout(() => c.playSound('espectro.ogg'), 900);
    c.showText('Empujo la losa del costado y cede... Dentro no hay huesos: hay un libro. ¡Y no estoy sola! Una figura se alza junto al sarcófago.');
  };
  zone(cri, 'sarcofago', 'Sarcófago', [518, 200, 800, 392], [650, 420], {
    'LOOK AT': (c: Ctx) => c.showText(c.gameState.libro_cogido ? 'Vacío. El yacente parece más tranquilo.' : c.gameState.sarcofago_abierto ? 'El costado está abierto. Dentro hay un libro grueso, encuadernado en piel.' : '"Aquí yace Álvaro, primer Marqués de Çela. Guardó lo que debió devolver." La losa del costado está suelta.'),
    'OPEN': abrir, 'PUSH': abrir, 'PICK UP': (c: Ctx) => c.gameState.sarcofago_abierto ? abrir(c) : c.showText('Primero habrá que abrirlo.'), 'USE': abrir
  }, { primaryVerb: 'OPEN' });
  const arbol = (): DialogueTree => ({
    start: {
      options: [
        { text: '¿Quién sois?', response: 'Álvaro de Çela, primer Marqués... y último prisionero de esta casa.', next: 'start' },
        { text: '¿Qué pacto sellasteis?', response: 'Juré ante el Rey que estas tierras nunca tuvieron dueño. Mentí, y mi título nació de esa mentira.', next: 'start' },
        { text: '¿Cuál es el tesoro?', response: 'No es oro. Es el Libro del Repartimiento: nombra a las familias que labraron esta tierra cuatro siglos. Lo escondí en mi propia tumba.', next: 'start' },
        { text: '¿Cómo puedo liberaros?', response: 'Devolvedme el pacto que firmé, para que deje de atarme. Y poned el libro verdadero en el altar, en lugar del mío.', next: 'start' },
        { text: 'Debo seguir.', response: 'Daos prisa. Llevo trescientos años esperando.', next: 'EXIT' },
      ]
    }
  });
  cri.addHotspot(new Hotspot({
    name: 'espectro', label: 'Espectro del Marqués', imageFile: 'espectro.png', numFrames: 4, animSpeed: 260, x: 556, y: 446, scale: 1,
    walkTo: { x: 436, y: 438 }, primaryVerb: 'TALK TO', showFlag: 'sarcofago_abierto',
    actions: {
      'LOOK AT': 'Melena, bigote, encajes y una capa que no pesa nada. Es el hombre del sarcófago.',
      'TALK TO': (c: Ctx) => c.startDialogue(arbol(), 'start', cri.getHotspotByName('espectro')),
      'PUSH': 'Mi mano lo atraviesa. Qué frío.', 'PICK UP': 'No se puede coger a un fantasma.', 'USE': 'No sabría ni por dónde empezar.',
      'GIVE_pacto_ON_espectro': (c: Ctx) => {
        if (c.gameState.pacto_entregado) return;
        c.deleteItem('pacto'); c.playSound('espectro.ogg'); c.setFlag('pacto_entregado', true);
        c.showText('El Espectro toma el pergamino y este arde con una llama azul. "Ya no me ata. Ahora, el libro... al altar."');
      },
      'GIVE_libro_ON_espectro': 'Niega con la cabeza y señala el altar.',
      'USE_pacto_ON_espectro': 'Mejor se lo doy.',
    }
  }));

  return scenes;
}
