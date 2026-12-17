// Contenido narrativo que el motor necesita fuera de las escenas:
// objetos de inventario, combinaciones, cinemáticas y nombres de lugares.
import { InventoryItem } from '../types';
import { LAYOUT } from './layout';

const it = (id: string, name: string, description: string, imageFile = `${id}.png`): InventoryItem =>
  ({ id, name, imageFile, description });

export const ITEMS: Record<string, InventoryItem> = {
  cuaderno: it('cuaderno', 'Cuaderno de campo', 'Mi cuaderno de tesis: "La Alquería de la Luna Menguante, siglos XI a XVII". Aquí apunto todo lo que encuentro.'),
  mechero: it('mechero', 'Mechero', 'Mi mechero. Lo único moderno que hay en estas ruinas.'),
  candil: it('candil', 'Candil', 'Un candil de latón. Está seco, sin una gota de aceite.'),
  candil_aceite: it('candil_aceite', 'Candil con aceite', 'El candil, cargado de aceite viejo. Solo le falta una llama.'),
  candil_encendido: it('candil_encendido', 'Candil encendido', 'Arde con una llama pequeña y firme. Con esto puedo bajar a cualquier sitio.'),
  mapa: it('mapa', 'Plano de la alquería', 'Un plano antiguo de la finca.'),
  fragmento1: it('fragmento1', 'Hoja del diario', '"Mi título nació de un pacto que no puedo confesar. Tras mi propio rostro guardo la llave de lo que más temo." Firmado: Álvaro, Marqués de Çela.'),
  llave: it('llave', 'Llave de hierro', 'Una llave pequeña de hierro, con una luna grabada.'),
  astrolabio: it('astrolabio', 'Astrolabio', 'Un astrolabio andalusí de latón. En el reverso dice: "Sobre la estrella de la torre, la noche obedece".'),
  fragmento2: it('fragmento2', 'Segunda hoja del diario', '"Solo la luna enseña mi escondite. Pulsa como se siembra el patio: primero el fruto de Granada, luego la luna que mengua, después el olivo y al final la estrella."'),
  cuerda: it('cuerda', 'Cuerda de esparto', 'Una cuerda de esparto, larga y todavía fuerte.'),
  engranaje: it('engranaje', 'Engranaje', 'Una rueda dentada de bronce. Es una pieza de la prensa de la almazara.'),
  husillo: it('husillo', 'Husillo', 'El husillo roscado de una prensa de aceite. Pesa lo suyo.'),
  pacto: it('pacto', 'El pacto del Marqués', '"Juro ante Su Majestad que estas tierras no tuvieron dueño." Lleva el sello de Çela... y es mentira.'),
  libro: it('libro', 'Libro del Repartimiento', 'El registro de las familias que labraron esta tierra durante cuatro siglos. Este es el tesoro: la verdad.'),
};

export const SCENE_NAMES: Record<string, string> = {
  PATIO: 'Patio', BIBLIOTECA: 'Biblioteca', APOSENTOS: 'Aposentos del Marqués', ALMAZARA: 'Almazara',
  TORRE: 'Torre de vigía', JARDIN: 'Jardín', POZO: 'Pozo seco', CRIPTA: 'Cripta',
};

const pt = (p: readonly number[]) => ({ x: p[0], y: p[1] });
const C = LAYOUT.centro, M = LAYOUT.mapa;

export const STORY = {
  items: ITEMS,
  startScene: 'PATIO',
  startPos: pt(LAYOUT.inicio),
  startItems: ['cuaderno', 'mechero'],

  intro: [
    { image: 'cine_noche.png', text: 'Axarquía malagueña. La Alquería de la Luna Menguante lleva siglos abandonada.', duration: 5.5 },
    { image: 'cine_incendio.png', text: '1487. Sus moradores la incendiaron antes que rendirla.', duration: 5 },
    { image: 'cine_marques.png', text: 'Dos siglos después, el primer Marqués de Çela selló un pacto oscuro y escondió un tesoro que no era de oro.', duration: 7 },
    { image: 'cine_logo.png', text: '', music: 'sintonia3.ogg', effect: 'zoom_out' as const, duration: 6.0, zoomIntensity: 0.8 },
  ],
  victorySay: [
    'El libro se abre solo sobre el atril. Cientos de nombres, casa por casa, olivo por olivo.',
    'El Marqués se inclina... y se deshace como humo al amanecer.',
  ],
  ending: [
    { image: 'cine_cripta.png', text: 'El Libro del Repartimiento volvió a la luz, y con él los nombres que el Marqués borró.', music: 'final.ogg', duration: 6.5 },
    { image: 'cine_alba.png', text: 'Amaneció sobre la alquería. Isabel ya tenía su tesis... y la finca, por fin, descanso.', effect: 'zoom_out' as const, zoomIntensity: 0.25, duration: 7 },
    { image: 'cine_fin.png', text: 'GRACIAS POR JUGAR', effect: 'zoom_out' as const, zoomIntensity: 0.5, duration: 8.0, waitForInput: true },
  ],

  /** Frase de Isabel al entrar por primera vez en cada lugar */
  enterText(sceneId: string, gs: Record<string, any>): string | null {
    const key = `visto_${sceneId}`;
    if (gs[key]) return null;
    gs[key] = true;
    return ({
      PATIO: 'La Alquería de la Luna Menguante. Tres años de tesis para llegar hasta aquí. Empecemos por la biblioteca.',
      BIBLIOTECA: 'La biblioteca del Marqués. Lo que no se llevaron los saqueadores se lo comió el polvo.',
      APOSENTOS: 'Los aposentos del Marqués. Ese retrato no me quita ojo.',
      ALMAZARA: 'La almazara. A la prensa le faltan piezas, pero la viga sigue entera.',
      TORRE: 'La torre de vigía. Desde aquí se ve media Axarquía.',
      JARDIN: 'El jardín, la fuente de cinco caños... y la vieja mezquita, sellada con una losa.',
      POZO: 'El fondo del pozo. Hace siglos que aquí no hay agua.',
      CRIPTA: 'La cripta de los Çela. Hace un frío que no es de este mundo.',
    } as Record<string, string>)[sceneId] || null;
  },

  /** Combinar dos objetos del inventario. Devuelve el texto a mostrar. */
  craft(a: InventoryItem, b: InventoryItem, inv: { add: (i: InventoryItem) => void; remove: (id: string) => void; sound: (s: string) => void }): string {
    const ids = [a.id, b.id].sort().join('+');
    if (ids === 'candil_aceite+mechero') {
      inv.remove('candil_aceite'); inv.add(ITEMS.candil_encendido); inv.sound('medal.ogg');
      return 'La mecha prende a la primera. Ya tengo luz.';
    }
    if (ids === 'candil+mechero') return 'Sin aceite no prende. La mecha está seca.';
    if (ids === 'fragmento1+fragmento2') return 'Las dos hojas son de la misma mano: la del Marqués.';
    if (ids.includes('cuaderno')) return 'Lo apunto en el cuaderno. Siempre viene bien.';
    return 'Eso no tiene sentido.';
  },

  mapDestinations: (['PATIO', 'BIBLIOTECA', 'APOSENTOS', 'ALMAZARA', 'TORRE', 'JARDIN'] as const).map(id => ({
    sceneId: id, i18nKey: id, fallbackName: SCENE_NAMES[id],
    mapX: M[id][0], mapY: M[id][1], spawnPoint: pt((C as any)[id.toLowerCase()]),
  })),
};
