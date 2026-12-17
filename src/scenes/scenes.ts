// ════════════════════════════════════════════════════════════════════════
//  EL MISTERIO DE LA ALQUERÍA PERDIDA: escenas, objetos y puzles
//  Las coordenadas salen de layout.ts (generado por tools/build.py).
// ════════════════════════════════════════════════════════════════════════
import { Hotspot } from '../engine/Hotspot';
import { Scene } from '../engine/Scene';
import { DialogueTree, HotspotActionContext as Ctx, HotspotConfig } from '../types';
import { LAYOUT } from './layout';
import { ITEMS, SCENE_NAMES } from './story';
import { DETALLES } from './detalles';

const SP = LAYOUT.sprites as Record<string, any>;
const ZN = LAYOUT.zonas as Record<string, Record<string, any>>;
const DR = LAYOUT.puertas as Record<string, Record<string, any>>;
const pt = (p: number[]) => ({ x: p[0], y: p[1] });
const ORDEN = ['granada', 'luna', 'olivo', 'estrella'];

export function createScenes(
  gs: Record<string, any>,
  onSceneEnter?: (sceneId: string) => void,
  _activeChar: string = 'Isabel'
): Record<string, Scene> {
  const scenes: Record<string, Scene> = {};

  // Fondo de cada sala según el estado (día/noche, panel, sarcófago)
  const bg = (room: string): string => {
    if (room === 'pozo') return 'pozo.png';
    if (room === 'cripta') return gs.sarcofago_abierto ? 'cripta_abierta.png' : 'cripta.png';
    const base = room === 'aposentos' && gs.noche ? 'aposentos_abierto' : room;
    return `${base}${gs.noche ? '_noche' : ''}.png`;
  };
  const refresh = () => { for (const s of Object.values(scenes)) s.setBackground(bg(s.id.toLowerCase())); };

  const mk = (room: string, music: string, steps: string, dark = false): Scene => {
    const id = room.toUpperCase();
    const s = new Scene(id, SCENE_NAMES[id], bg(room), `${room}_bm.png`, [0.8, 1.08], [315, 440], [], music, dark);
    s.stepSoundKey = steps;
    s.onEnter = () => onSceneEnter?.(id);
    s.setGameState(gs);
    scenes[id] = s;
    // Animaciones de ambiente y primer plano
    for (const a of ((LAYOUT.ambiente as any)[room] || []) as any[]) {
      s.addAmbient({ imageFile: a.file, numFrames: a.frames, animSpeed: a.speed, x: a.x, y: a.y, scale: 1, moveTo: a.moveTo ? pt(a.moveTo) : undefined, moveSpeed: a.moveSpeed, loopMove: true, showFlag: a.show, hideFlag: a.hide });
    }
    // Detalles del decorado que se pueden examinar
    const dz = (LAYOUT.detalles as any)[room] || {};
    for (const d of DETALLES[room] || []) {
      const z = dz[d.key];
      if (z) s.addHotspot(new Hotspot({ name: d.key, label: d.label, ...z.rect, walkTo: pt(z.at), primaryVerb: 'LOOK AT', actions: d.actions }));
    }
    return s;
  };
  // Zona invisible (parte del decorado)
  const zone = (s: Scene, key: string, label: string, cfg: Partial<HotspotConfig>) => {
    const z = ZN[s.id.toLowerCase()][key];
    s.addHotspot(new Hotspot({ name: key, label, ...z.rect, walkTo: pt(z.at), primaryVerb: 'LOOK AT', ...cfg }));
  };
  // Objeto con gráfico propio
  const spr = (s: Scene, key: string, label: string, cfg: Partial<HotspotConfig> = {}): Hotspot => {
    const q = SP[key];
    const h = new Hotspot({
      name: key, label, imageFile: q.file, x: q.x, y: q.y, scale: 1, numFrames: q.frames, loopAnimation: false,
      walkTo: q.at ? pt(q.at) : undefined, primaryVerb: 'LOOK AT', ...cfg
    });
    s.addHotspot(h);
    return h;
  };
  const door = (s: Scene, to: string, flag?: string) => {
    const room = s.id.toLowerCase(), p = DR[room][to], r = p.rect;
    const x0 = Math.min(r.x, p.at[0] - 14), y0 = Math.min(r.y, p.at[1] - 10);
    const x1 = Math.max(r.x + r.width, p.at[0] + 14), y1 = Math.max(r.y + r.height, p.at[1] + 10);
    s.addExit({ x: x0, y: y0, width: x1 - x0, height: y1 - y0 }, to.toUpperCase(), pt(DR[to][room].spawn), 'FADE', flag, pt(p.at));
  };
  const take = (s: Scene, flag: string, itemId: string, text: string) => (c: Ctx) => {
    c.playSound('coger.ogg'); c.setFlag(flag, true); c.addItem(ITEMS[itemId]); c.showText(text);
  };

  // ══════════ PATIO ══════════
  const patio = mk('patio', 'ambiente.ogg', 'step.ogg');
  for (const to of ['biblioteca', 'aposentos', 'almazara', 'torre', 'jardin']) door(patio, to);
  zone(patio, 'alberca', 'Alberca', {
    actions: {
      'LOOK AT': 'La alberca del patio. El agua refleja el cielo como un espejo.',
      'USE': 'No he venido a bañarme.', 'PICK UP': 'No tengo dónde llevar agua.'
    }
  });
  zone(patio, 'celosia', 'Celosía', {
    actions: { 'LOOK AT': 'Una ventana con celosía de madera. Desde detrás se veía sin ser visto.', 'OPEN': 'No es una puerta.', 'PUSH': 'Está bien sujeta al muro.' }
  });
  const azPatio: Record<string, string> = {
    granada: 'Un azulejo con una granada. Es el primero que pisa quien entra desde la biblioteca.',
    luna: 'Un azulejo con una luna menguante, el emblema de la alquería.',
    olivo: 'Un azulejo con un olivo. De aquí salía el aceite de la almazara.',
    estrella: 'Un azulejo con una estrella de ocho puntas.',
  };
  for (const g of ORDEN) zone(patio, `az_${g}`, `Azulejo (${g})`, {
    actions: { 'LOOK AT': azPatio[g], 'PUSH': 'Está firme. Este no se mueve.', 'PICK UP': 'Ni hablar. Esto es patrimonio.' }
  });

  // ══════════ BIBLIOTECA ══════════
  const bib = mk('biblioteca', 'ambiente.ogg', 'step_rug.ogg');
  door(bib, 'patio');
  zone(bib, 'estanteria1', 'Estantería', { actions: { 'LOOK AT': 'Tratados de agricultura, pleitos de lindes... Nada sobre el pacto.', 'PICK UP': 'Si toco uno, se deshace.' } });
  zone(bib, 'estanteria2', 'Estantería', { actions: { 'LOOK AT': 'Crónicas de la conquista de Málaga. Falta un tomo: alguien lo arrancó.', 'PUSH': 'No hay pasadizo detrás. Lo he comprobado.' } });
  zone(bib, 'ventana', 'Ventana', { actions: { 'LOOK AT': 'Da al patio. La celosía filtra la luz.', 'OPEN': 'Está atrancada.' } });
  zone(bib, 'mesa', 'Mesa de estudio', { actions: { 'LOOK AT': 'La mesa donde escribía el Marqués. Aún quedan manchas de tinta.' } });
  zone(bib, 'libros', 'Libros caídos', {
    primaryVerb: 'LOOK AT',
    actions: {
      'LOOK AT': (c: Ctx) => {
        if (c.gameState.frag1_cogido) { c.showText('Solo quedan tapas roídas.'); return; }
        take(bib, 'frag1_cogido', 'fragmento1', 'Entre los libros caídos hay una hoja suelta... ¡Es del diario del Marqués!')(c);
      },
      'PICK UP': (c: Ctx) => {
        if (c.gameState.frag1_cogido) { c.showText('Ya me llevé lo único que valía.'); return; }
        take(bib, 'frag1_cogido', 'fragmento1', 'Una hoja suelta del diario del Marqués. Me la llevo.')(c);
      }
    }
  });
  spr(bib, 'candil', 'Candil', {
    primaryVerb: 'PICK UP', flagName: 'candil_cogido',
    actions: { 'LOOK AT': 'Un candil de latón sobre la mesa.', 'PICK UP': take(bib, 'candil_cogido', 'candil', 'Un candil. Seco, pero entero. Me lo llevo.') }
  });
  spr(bib, 'plano', 'Plano', {
    primaryVerb: 'PICK UP', flagName: 'plano_cogido',
    actions: { 'LOOK AT': 'Un plano de la finca tirado sobre la alfombra.', 'PICK UP': take(bib, 'plano_cogido', 'mapa', 'Un plano de la alquería. Con esto me muevo rápido (úsalo desde el inventario).') }
  });
  const cofre = spr(bib, 'cofre', 'Cofre', {
    primaryVerb: 'OPEN',
    actions: {
      'LOOK AT': (c: Ctx) => c.showText(c.gameState.cofre_abierto ? 'Vacío. Ya tengo lo que guardaba.' : 'Un cofre con cerradura de hierro. Tiene una luna grabada.'),
      'OPEN': (c: Ctx) => c.showText(c.gameState.cofre_abierto ? 'Ya está abierto.' : 'Cerrado con llave.'),
      'PUSH': 'Pesa como un muerto.',
      'USE_llave_ON_cofre': (c: Ctx) => {
        c.playSound('puerta.ogg'); c.setFlag('cofre_abierto', true); cofre.currentFrame = 1;
        c.deleteItem('llave'); c.addItem(ITEMS.astrolabio); c.addItem(ITEMS.fragmento2);
        c.showText('¡Clac! Dentro hay un astrolabio y otra hoja del diario.');
      }
    }
  });
  if (gs.cofre_abierto) cofre.currentFrame = 1;

  // ══════════ APOSENTOS ══════════
  const apo = mk('aposentos', 'ambiente.ogg', 'step_wood.ogg');
  door(apo, 'patio');
  zone(apo, 'ventana', 'Ventana', { actions: { 'LOOK AT': (c: Ctx) => c.showText(c.gameState.noche ? 'La luna entra de lleno y da justo en la pared de enfrente.' : 'De día no entra más que polvo y sol.') } });
  zone(apo, 'cama', 'Cama con dosel', { actions: { 'LOOK AT': 'La cama del Marqués. Nadie ha dormido aquí en trescientos años.', 'USE': 'Ni loca.', 'OPEN': 'Debajo solo hay pelusas centenarias.' } });
  zone(apo, 'escritorio', 'Escritorio', { actions: { 'LOOK AT': 'Un escritorio con un tintero seco.', 'OPEN': 'Los cajones están vacíos.' } });
  zone(apo, 'pared', 'Pared', { flagName: 'noche', actions: { 'LOOK AT': 'Una pared lisa. Demasiado lisa para una casa tan recargada.', 'PUSH': 'Suena a hueco, pero no cede.' } });
  spr(apo, 'retrato', 'Retrato del Marqués', {
    primaryVerb: 'LOOK AT', flagName: 'retrato_caido',
    actions: {
      'LOOK AT': 'Don Álvaro, primer Marqués de Çela. "Tras mi propio rostro..." decía la hoja.',
      'PICK UP': 'Está colgado muy alto. Pero puedo tirar del marco.',
      'PUSH': 'Se balancea. Detrás hay algo.',
      'PULL': (c: Ctx) => { c.playSound('puerta.ogg'); c.setFlag('retrato_caido', true); c.showText('¡Cuidado! El retrato cae... y detrás había una llave colgada de un clavo.'); },
      'OPEN': 'No se abre. Pero quizá se descuelga.'
    }
  });
  spr(apo, 'retrato_suelo', 'Retrato caído', { showFlag: 'retrato_caido', actions: { 'LOOK AT': 'Desde el suelo me sigue mirando igual de mal.', 'PICK UP': 'Pesa demasiado.' } });
  spr(apo, 'llave', 'Llave', {
    primaryVerb: 'PICK UP', showFlag: 'retrato_caido', flagName: 'llave_cogida',
    actions: { 'LOOK AT': 'Una llave pequeña con una luna grabada.', 'PICK UP': take(apo, 'llave_cogida', 'llave', 'La llave del Marqués. ¿Qué abrirá?') }
  });
  const azTxt: Record<string, string> = { granada: 'la granada', luna: 'la luna', olivo: 'el olivo', estrella: 'la estrella' };
  for (const g of ORDEN) zone(apo, `az_${g}`, `Azulejo (${g})`, {
    primaryVerb: 'PUSH', showFlag: 'noche', flagName: 'panel_abierto',
    actions: {
      'LOOK AT': `La luz de la luna revela un azulejo: ${azTxt[g]}. Los mismos cuatro símbolos que en el patio.`,
      'PUSH': (c: Ctx) => {
        if (g === ORDEN[c.gameState.az_paso || 0]) {
          const paso = (c.gameState.az_paso || 0) + 1;
          c.setFlag('az_paso', paso); c.playSound('coger.ogg');
          if (paso === ORDEN.length) { c.playSound('mecanismo.ogg'); c.setFlag('panel_abierto', true); c.showText('Los cuatro azulejos se hunden... ¡y la pared se abre! Hay un hueco con un pergamino.'); }
          else c.showText(`Pulso ${azTxt[g]}. Se hunde con un chasquido.`);
        } else { c.setFlag('az_paso', 0); c.playSound('step_wood.ogg'); c.showText('Clac... y todos vuelven a su sitio. Ese no era el orden.'); }
      }
    }
  });
  spr(apo, 'hueco', 'Hueco secreto', { showFlag: 'panel_abierto', actions: { 'LOOK AT': 'El escondite del Marqués. Tres siglos sin que nadie lo abriera.' } });
  spr(apo, 'pacto', 'Pergamino', {
    primaryVerb: 'PICK UP', showFlag: 'panel_abierto', flagName: 'pacto_cogido',
    actions: { 'LOOK AT': 'Un pergamino con el sello de los Çela.', 'PICK UP': take(apo, 'pacto_cogido', 'pacto', 'El pacto del Marqués. Juró que estas tierras no tenían dueño... ¿Y los que las labraron?') }
  });

  // ══════════ ALMAZARA ══════════
  const alm = mk('almazara', 'ambiente.ogg', 'step.ogg');
  door(alm, 'patio');
  zone(alm, 'ventana', 'Ventanuco', { actions: { 'LOOK AT': 'Un ventanuco alto. Por ahí entra la única luz de la almazara.' } });
  zone(alm, 'molino', 'Molino de piedra', { actions: { 'LOOK AT': 'El alfarje: la piedra que molía la aceituna.', 'PUSH': 'Haría falta una mula.', 'USE': 'Sin mula y sin aceitunas, poco voy a moler.' } });
  zone(alm, 'tinajas', 'Tinajas', {
    actions: {
      'LOOK AT': 'Tinajas de aceite. En el fondo de una queda un dedo, espeso y rancio.',
      'OPEN': 'Ya están destapadas. Huele a siglos.',
      'PICK UP': 'Pesan más que yo.',
      'USE_candil_ON_tinajas': (c: Ctx) => { c.deleteItem('candil'); c.addItem(ITEMS.candil_aceite); c.playSound('coger.ogg'); c.showText('Lleno el candil con el aceite del fondo. Rancio, pero arderá.'); },
      'USE_candil_aceite_ON_tinajas': 'Ya está lleno.', 'USE_candil_encendido_ON_tinajas': 'Ya está lleno y encendido.'
    }
  });
  const piezas = (c: Ctx) => !!(c.gameState.engranaje_puesto && c.gameState.husillo_puesto);
  zone(alm, 'prensa', 'Prensa de viga', {
    actions: {
      'LOOK AT': (c: Ctx) => c.showText(piezas(c) ? 'La prensa está completa. Solo falta tirar de la palanca.'
        : c.gameState.engranaje_puesto ? 'El engranaje está en su eje. Aún falta el husillo.'
          : c.gameState.husillo_puesto ? 'El husillo está puesto. Aún falta un engranaje.'
            : 'Una prensa de viga. Le faltan el husillo y un engranaje. Según el plano, su contrapeso mueve una losa del jardín.'),
      'USE': 'La prensa se acciona con la palanca.', 'PUSH': 'La viga no se mueve a mano.',
      'USE_engranaje_ON_prensa': (c: Ctx) => { c.deleteItem('engranaje'); c.setFlag('engranaje_puesto', true); c.playSound('medal.ogg'); c.showText('El engranaje encaja en su eje.'); },
      'USE_husillo_ON_prensa': (c: Ctx) => { c.deleteItem('husillo'); c.setFlag('husillo_puesto', true); c.playSound('medal.ogg'); c.showText('Enrosco el husillo en la viga. Ajusta perfecto.'); },
    }
  });
  spr(alm, 'engranaje_puesto', 'Engranaje', { showFlag: 'engranaje_puesto', actions: { 'LOOK AT': 'Bien encajado.', 'PICK UP': 'Con lo que me ha costado ponerlo.' } });
  spr(alm, 'husillo_puesto', 'Husillo', { showFlag: 'husillo_puesto', actions: { 'LOOK AT': 'Roscado en su sitio.', 'PICK UP': 'Mejor se queda donde está.' } });
  spr(alm, 'cuerda', 'Cuerda', {
    primaryVerb: 'PICK UP', flagName: 'cuerda_cogida',
    actions: { 'LOOK AT': 'Una cuerda de esparto colgada de un gancho.', 'PICK UP': take(alm, 'cuerda_cogida', 'cuerda', 'Una cuerda larga. Seguro que hace falta.') }
  });
  const palanca = spr(alm, 'palanca', 'Palanca', {
    primaryVerb: 'PULL',
    actions: {
      'LOOK AT': 'La palanca que libera el contrapeso de la prensa.',
      'PUSH': 'Hacia ahí no va.',
      'USE': 'Hay que tirar de ella.',
      'PULL': (c: Ctx) => {
        if (c.gameState.prensa_activada) { c.showText('Ya hizo su trabajo.'); return; }
        if (!piezas(c)) { c.playSound('step_wood.ogg'); c.showText('La palanca gira en vacío. A la prensa le faltan piezas.'); return; }
        c.playSound('mecanismo.ogg'); c.setFlag('prensa_activada', true); palanca.currentFrame = 1;
        c.showText('La viga baja, el contrapeso cae... y fuera, en el jardín, suena piedra arrastrándose.');
      }
    }
  });
  if (gs.prensa_activada) palanca.currentFrame = 1;

  // ══════════ TORRE ══════════
  const torre = mk('torre', 'ambiente.ogg', 'step.ogg');
  door(torre, 'patio');
  zone(torre, 'horizonte', 'Horizonte', { actions: { 'LOOK AT': (c: Ctx) => c.showText(c.gameState.noche ? 'La luna menguante sobre la Axarquía. Como en el escudo de la casa.' : 'Viñas, almendros y olivos hasta el mar. Todavía es de día.') } });
  zone(torre, 'hito', 'Garita', { actions: { 'LOOK AT': (c: Ctx) => c.showText(c.gameState.engranaje_cogido ? 'La garita de los vigías. La hornacina está vacía.' : 'La garita de los vigías. En la hornacina brilla algo metálico.') } });
  zone(torre, 'estrella', 'Estrella del suelo', { actions: { 'LOOK AT': 'Una estrella de ocho puntas dentro de un círculo. Parece un instrumento, no un adorno.', 'PUSH': 'Es parte del suelo.' } });
  zone(torre, 'pedestal', 'Pedestal', {
    primaryVerb: 'LOOK AT',
    actions: {
      'LOOK AT': (c: Ctx) => c.showText(c.gameState.noche ? 'El astrolabio marca la medianoche. No pienso tocarlo.' : 'Un pedestal en el centro de la estrella, con una muesca redonda. Aquí encajaba algo.'),
      'USE': 'Con las manos vacías no hago nada.',
      'USE_astrolabio_ON_pedestal': (c: Ctx) => {
        c.deleteItem('astrolabio'); c.playSound('espectro.ogg'); c.setFlag('noche', true); refresh();
        c.showText('Encajo el astrolabio en la muesca... El cielo gira sobre mi cabeza. ¡Ha caído la noche sobre la alquería!');
      }
    }
  });
  spr(torre, 'engranaje', 'Engranaje', {
    primaryVerb: 'PICK UP', flagName: 'engranaje_cogido',
    actions: { 'LOOK AT': 'Una rueda dentada de bronce. ¿Qué hace en una torre?', 'PICK UP': take(torre, 'engranaje_cogido', 'engranaje', 'Un engranaje. Alguien lo escondió aquí para que la prensa no volviera a funcionar.') }
  });
  spr(torre, 'astrolabio', 'Astrolabio', { showFlag: 'noche', actions: { 'LOOK AT': 'Marca la medianoche, sea la hora que sea.', 'PICK UP': 'Si lo quito, a saber qué pasa. Se queda.' } });

  // ══════════ JARDÍN ══════════
  const jar = mk('jardin', 'ambiente.ogg', 'step_grass.ogg');
  door(jar, 'patio');
  door(jar, 'cripta', 'prensa_activada');
  zone(jar, 'mezquita', 'Antigua mezquita', { actions: { 'LOOK AT': 'La mezquita de la alquería, luego capilla de los Çela. Debajo está la cripta familiar.' } });
  zone(jar, 'fuente', 'Fuente de cinco caños', { actions: { 'LOOK AT': 'La fuente de cinco caños. El agua sigue corriendo después de mil años.', 'USE': 'Está helada.', 'PICK UP': 'No tengo dónde llevar agua.' } });
  zone(jar, 'olivo', 'Olivo viejo', { actions: { 'LOOK AT': 'Un olivo milenario con el tronco hueco. Estaba aquí antes que el Marqués.', 'PUSH': 'Lleva mil años sin moverse.', 'OPEN': 'El hueco del tronco está vacío.' } });
  const bajar = (c: Ctx) => {
    if (!c.gameState.soga_puesta) { c.showText('Es un pozo seco y muy hondo. Sin algo para descolgarme, ni lo intento.'); return; }
    if (!c.hasItem('candil_encendido')) { c.showText('Ahí abajo no se ve nada. No bajo a oscuras.'); return; }
    c.goTo('POZO', pt(LAYOUT.centro.pozo as any));
  };
  zone(jar, 'pozo', 'Pozo seco', {
    primaryVerb: 'USE',
    actions: {
      'LOOK AT': (c: Ctx) => c.showText(c.gameState.soga_puesta ? 'La cuerda cuelga hasta el fondo. Puedo bajar.' : 'Un pozo seco. Tiro una piedra... tarda en sonar. Y suena a metal.'),
      'USE': bajar, 'OPEN': 'No tiene tapa.',
      'USE_cuerda_ON_pozo': (c: Ctx) => { c.deleteItem('cuerda'); c.setFlag('soga_puesta', true); c.playSound('coger.ogg'); c.showText('Ato la cuerda al travesaño y la dejo caer. Llega al fondo.'); },
      'USE_candil_encendido_ON_pozo': bajar,
    }
  });
  spr(jar, 'soga', 'Cuerda', { showFlag: 'soga_puesta', primaryVerb: 'USE', actions: { 'LOOK AT': 'Bien atada.', 'USE': bajar, 'PICK UP': 'La necesito ahí.' } });
  spr(jar, 'losa', 'Losa de piedra', {
    flagName: 'prensa_activada', primaryVerb: 'LOOK AT',
    actions: {
      'LOOK AT': 'Una losa con una luna menguante sella la entrada. Unas cadenas se pierden bajo tierra hacia la almazara.',
      'PUSH': 'Ni con diez como yo.', 'PULL': 'Imposible.', 'OPEN': 'A mano no hay manera. Algo la mueve desde otro sitio.'
    }
  });

  // ══════════ POZO ══════════
  const pozo = mk('pozo', 'cripta.ogg', 'step.ogg', true);
  const subir = (c: Ctx) => c.goTo('JARDIN', pt(ZN.jardin.pozo.at));
  const soga = DR.pozo.jardin;
  pozo.addHotspot(new Hotspot({ name: 'soga_pozo', label: 'Cuerda', ...soga.rect, walkTo: pt(soga.at), primaryVerb: 'USE', actions: { 'LOOK AT': 'Mi camino de vuelta.', 'USE': subir, 'PULL': subir, 'PICK UP': 'Y luego, ¿cómo subo?' } }));
  zone(pozo, 'muro', 'Muro del pozo', { actions: { 'LOOK AT': 'Sillares húmedos. Alguien grabó una fecha: 1689.', 'PUSH': 'Macizo.' } });
  spr(pozo, 'husillo', 'Husillo', {
    primaryVerb: 'PICK UP', flagName: 'husillo_cogido',
    actions: { 'LOOK AT': 'Un cilindro roscado de hierro. Es de una prensa.', 'PICK UP': take(pozo, 'husillo_cogido', 'husillo', 'El husillo de la prensa. Lo tiraron al pozo para que nadie abriera la cripta.') }
  });

  // ══════════ CRIPTA ══════════
  const cri = mk('cripta', 'cripta.ogg', 'step.ogg');
  door(cri, 'jardin');
  zone(cri, 'nichos', 'Nichos', { actions: { 'LOOK AT': 'Nichos de los Çela. Todas las lápidas piden lo mismo: perdón.', 'OPEN': 'Dejemos descansar a los que pueden.' } });
  const arbol = (): DialogueTree => ({
    start: {
      options: [
        { text: '¿Quién sois?', response: 'Álvaro de Çela, primer Marqués... y último prisionero de esta casa.', next: 'start' },
        { text: '¿Qué pacto sellasteis?', response: 'Juré ante el Rey que estas tierras nunca tuvieron dueño. Mentí, y mi título nació de esa mentira.', next: 'start' },
        { text: '¿Cuál es el tesoro?', response: 'No es oro. Es el Libro del Repartimiento: nombra a las familias que labraron esta tierra cuatro siglos. Lo escondí bajo mi losa.', next: 'start' },
        { text: '¿Cómo puedo liberaros?', response: 'Devolvedme el pacto que firmé, para que deje de atarme. Y poned el libro en el atril, a la vista de quien quiera leerlo.', next: 'start' },
        { text: 'Debo seguir.', response: 'Daos prisa. Llevo trescientos años esperando.', next: 'EXIT' },
      ]
    }
  });
  zone(cri, 'sarcofago', 'Sarcófago', {
    primaryVerb: 'OPEN',
    actions: {
      'LOOK AT': (c: Ctx) => c.showText(c.gameState.sarcofago_abierto ? 'Dentro no hay huesos. Solo estaba el libro.' : '"Aquí yace Álvaro, primer Marqués de Çela. Guardó lo que debió devolver."'),
      'PUSH': (c: Ctx) => c.showText(c.gameState.sarcofago_abierto ? 'Ya está abierto.' : 'Mejor lo intento abrir por la tapa.'),
      'OPEN': (c: Ctx) => {
        if (c.gameState.sarcofago_abierto) { c.showText('Ya está abierto.'); return; }
        c.playSound('mecanismo.ogg'); c.setFlag('sarcofago_abierto', true); refresh();
        setTimeout(() => c.playSound('espectro.ogg'), 900);
        c.showText('La tapa cede... Dentro hay un libro. ¡Y no estoy sola! Una figura se alza junto al sarcófago.');
      }
    }
  });
  spr(cri, 'atril', 'Atril', {
    primaryVerb: 'LOOK AT',
    actions: {
      'LOOK AT': 'Un atril de bronce vacío. Aquí se leía en voz alta.',
      'USE': 'Necesita un libro.',
      'USE_pacto_ON_atril': 'No. Esto no merece leerse en voz alta.',
      'USE_libro_ON_atril': (c: Ctx) => {
        if (!c.gameState.pacto_entregado) { c.playSound('espectro.ogg'); c.showText('El Espectro me cierra el paso. Mientras exista el pacto, no dejará que nadie lea el libro.'); return; }
        c.deleteItem('libro'); c.playSound('medal.ogg'); c.setFlag('libro_en_atril', true); c.setFlag('juego_completado', true);
      }
    }
  });
  spr(cri, 'libro_atril', 'Libro del Repartimiento', { showFlag: 'libro_en_atril', actions: { 'LOOK AT': 'Por fin a la vista de todos.' } });
  spr(cri, 'libro', 'Libro', {
    primaryVerb: 'PICK UP', showFlag: 'sarcofago_abierto', flagName: 'libro_cogido',
    actions: { 'LOOK AT': 'Un libro grueso, encuadernado en piel, con una luna en la tapa.', 'PICK UP': take(cri, 'libro_cogido', 'libro', 'El Libro del Repartimiento. Esto vale más que todo el oro de los Çela.') }
  });
  const f = LAYOUT.fantasma.cripta;
  cri.addHotspot(new Hotspot({
    name: 'espectro', label: 'Espectro del Marqués', imageFile: 'espectro.png', numFrames: 4, animSpeed: 220, x: f[0], y: f[1], scale: 1,
    walkTo: pt(LAYOUT.fantasma.cripta_at as any), primaryVerb: 'TALK TO', showFlag: 'sarcofago_abierto',
    actions: {
      'LOOK AT': 'Chambergo con pluma, gorguera y unos ojos que son dos agujeros. Es el hombre del retrato.',
      'TALK TO': (c: Ctx) => c.startDialogue(arbol(), 'start', cri.getHotspotByName('espectro')),
      'PUSH': 'Mi mano lo atraviesa. Qué frío.', 'PICK UP': 'No se puede coger a un fantasma.', 'USE': 'No sabría ni por dónde empezar.',
      'GIVE_pacto_ON_espectro': (c: Ctx) => {
        if (c.gameState.pacto_entregado) return;
        c.deleteItem('pacto'); c.playSound('espectro.ogg'); c.setFlag('pacto_entregado', true);
        c.showText('El Espectro toma el pergamino y este arde con una llama azul. "Ya no me ata. Ahora, el libro... al atril."');
      },
      'GIVE_libro_ON_espectro': 'Niega con la cabeza y señala el atril.',
      'USE_pacto_ON_espectro': 'Mejor se lo doy.',
    }
  }));

  return scenes;
}
