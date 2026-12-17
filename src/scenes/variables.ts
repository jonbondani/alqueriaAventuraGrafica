// ==========================================
//  VARIABLES GLOBALES: El Misterio de la Alquería Perdida
// ==========================================
export const GAME_STATE: Record<string, any> = {
  // Biblioteca
  frag1_cogido: false, plano_cogido: false, llave_cogida: false, cofre_abierto: false,
  // Jardín
  candil_cogido: false,
  // Almazara
  cuerda_cogida: false, barra_puesta: false, trinquete_puesto: false, prensa_activada: false,
  // Torre
  trinquete_cogido: false, noche: false,
  // Patio
  pozo_visto: false, barra_cogida: false, az_paso: 0, panel_abierto: false, pacto_cogido: false,
  // Cripta
  sarcofago_abierto: false, libro_cogido: false, pacto_entregado: false, juego_completado: false,
};

export enum GameStateType {
  TITLE = "TITLE", INTRO = "INTRO", EXPLORE = "EXPLORE", DIALOGUE = "DIALOGUE", MAP = "MAP",
  CUTSCENE = "CUTSCENE", ENDING = "ENDING", SAVELOAD = "SAVELOAD", LANGUAGE = "LANGUAGE"
}
