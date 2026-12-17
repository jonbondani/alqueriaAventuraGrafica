// Contenido narrativo que el motor necesita fuera de las escenas:
// objetos de inventario, combinaciones, cinemáticas y plano de viaje.
import { InventoryItem } from '../types';

const it = (id: string, name: string, description: string, imageFile = `${id}.png`): InventoryItem =>
  ({ id, name, imageFile, description });

export const ITEMS: Record<string, InventoryItem> = {
  cuaderno: it('cuaderno', 'Cuaderno de campo', 'Mi cuaderno de tesis: "La Alquería de la Luna Menguante, siglos XI a XVII". Aquí apunto todo lo que encuentro.'),
  mechero: it('mechero', 'Mechero', 'Mi mechero. Lo único moderno que hay en estas ruinas.'),
  candil: it('candil', 'Candil', 'Un candil de latón. Está seco, sin una gota de aceite.'),
  candil_aceite: it('candil_aceite', 'Candil con aceite', 'El candil, cargado de aceite recién prensado. Solo le falta una llama.'),
  candil_encendido: it('candil_encendido', 'Candil encendido', 'Arde con una llama pequeña y firme.'),
  mapa: it('mapa', 'Plano de la alquería', 'Un plano antiguo de la finca.'),
  fragmento1: it('fragmento1', 'Hoja del diario', '"Mi título nació de un pacto que no puedo confesar. Tras el pendón de mi casa guardo la llave de lo que más temo." Firmado: Álvaro, Marqués de Çela.'),
  llave: it('llave', 'Llave de hierro', 'Una llave pequeña de hierro, con una luna grabada.'),
  alidada: it('alidada', 'Alidada de bronce', 'La regla de puntería de un instrumento astronómico. Lleva grabado: "Devuélveme a mi esfera y la noche obedecerá".', 'astrolabio.png'),
  fragmento2: it('fragmento2', 'Segunda hoja del diario', '"Solo la luna enseña mi escondite, en el banco donde rezaba mi abuela. Pulsa primero el fruto de Granada, luego la luna que mengua, después el olivo y al final la estrella."'),
  cuerda: it('cuerda', 'Cuerda de esparto', 'Una cuerda de esparto, larga y todavía fuerte.'),
  trinquete: it('trinquete', 'Trinquete', 'Una rueda dentada de bronce. Es el trinquete que sujeta el husillo de una prensa.', 'engranaje.png'),
  barra: it('barra', 'Barra de hierro', 'La barra con la que se hace girar el husillo de la prensa. Pesa lo suyo.', 'husillo.png'),
  pacto: it('pacto', 'El pacto del Marqués', '"Juro ante Su Majestad que estas tierras no tuvieron dueño." Lleva el sello de Çela... y es mentira.'),
  libro: it('libro', 'Libro del Repartimiento', 'El registro de las familias que labraron esta tierra durante cuatro siglos. Este es el tesoro: la verdad.'),
};

export const SCENE_NAMES: Record<string, string> = {
  PATIO: 'Patio', BIBLIOTECA: 'Biblioteca', ALMAZARA: 'Almazara', TORRE: 'Torre de vigía', JARDIN: 'Jardín de la fuente', CRIPTA: 'Cripta',
};

export const STORY = {
  items: ITEMS,
  startScene: 'PATIO',
  startPos: { x: 420, y: 432 },
  startItems: ['cuaderno', 'mechero'],

  intro: [
    { image: 'cine_noche.jpg', text: 'Axarquía malagueña. La Alquería de la Luna Menguante lleva siglos abandonada.', duration: 5.5 },
    { image: 'cine_incendio.jpg', text: '1487. Sus moradores la incendiaron antes que rendirla.', duration: 5 },
    { image: 'cine_marques.jpg', text: 'Dos siglos después, el primer Marqués de Çela selló un pacto oscuro y escondió un tesoro que no era de oro.', duration: 7 },
    { image: 'cine_logo.jpg', text: '', music: 'sintonia3.ogg', effect: 'zoom_out' as const, duration: 6.0, zoomIntensity: 0.5 },
  ],
  victorySay: [
    'El libro se abre solo sobre el altar. Cientos de nombres, casa por casa, olivo por olivo.',
    'El Marqués se inclina... y se deshace como humo al amanecer.',
  ],
  ending: [
    { image: 'cine_cripta.jpg', text: 'El Libro del Repartimiento volvió a la luz, y con él los nombres que el Marqués borró.', music: 'final.ogg', duration: 6.5 },
    { image: 'cine_alba.jpg', text: 'Amaneció sobre la alquería. Isabel ya tenía su tesis... y la finca, por fin, descanso.', effect: 'zoom_out' as const, zoomIntensity: 0.25, duration: 7 },
    { image: 'cine_fin.jpg', text: 'GRACIAS POR JUGAR', effect: 'zoom_out' as const, zoomIntensity: 0.3, duration: 8.0, waitForInput: true },
  ],

  /** Frase de Isabel al entrar por primera vez en cada lugar */
  enterText(sceneId: string, gs: Record<string, any>): string | null {
    const key = `visto_${sceneId}`;
    if (gs[key]) return null;
    gs[key] = true;
    return ({
      PATIO: 'La Alquería de la Luna Menguante. Tres años de tesis para llegar hasta aquí. Empecemos por la biblioteca.',
      BIBLIOTECA: 'La biblioteca del Marqués. El pendón de los Çela sigue colgado, como si aún mandaran.',
      ALMAZARA: 'La almazara. La prensa de viga está casi entera, pero no parece que nadie pueda moverla.',
      TORRE: 'La torre de vigía. Esa esfera armilar vale más que toda mi beca.',
      JARDIN: 'El jardín de la fuente de los cinco caños. Mil años y el agua sigue corriendo.',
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

  mapDestinations: ([
    ['PATIO', 400, 300, 420, 430], ['BIBLIOTECA', 236, 376, 300, 440], ['TORRE', 580, 192, 520, 426],
    ['ALMAZARA', 492, 376, 450, 428], ['JARDIN', 392, 480, 420, 426],
  ] as const).map(([id, mx, my, sx, sy]) => ({ sceneId: id, i18nKey: id, fallbackName: SCENE_NAMES[id], mapX: mx, mapY: my, spawnPoint: { x: sx, y: sy } })),
};
