// ==========================================
//  VARIABLES GLOBALES: El Misterio de la Alquería Perdida
// ==========================================
export const GAME_STATE: Record<string, any> = {
  // Biblioteca
  candil_cogido: false, plano_cogido: false, frag1_cogido: false, cofre_abierto: false,
  // Aposentos del Marqués
  retrato_caido: false, llave_cogida: false, az_paso: 0, panel_abierto: false, pacto_cogido: false,
  // Almazara
  cuerda_cogida: false, engranaje_puesto: false, husillo_puesto: false, prensa_activada: false,
  // Torre
  engranaje_cogido: false, noche: false,
  // Jardín y pozo
  soga_puesta: false, husillo_cogido: false,
  // Cripta
  sarcofago_abierto: false, libro_cogido: false, pacto_entregado: false, juego_completado: false,
};

export enum GameStateType {
  TITLE = "TITLE", INTRO = "INTRO", EXPLORE = "EXPLORE", DIALOGUE = "DIALOGUE", MAP = "MAP",
  CUTSCENE = "CUTSCENE", ENDING = "ENDING", SAVELOAD = "SAVELOAD", LANGUAGE = "LANGUAGE"
}
