/* Frame-buster (A7/A39): o GitHub Pages não permite header de segurança,
   então a proteção contra framing é em JS — nunca declarar frame-ancestors
   na meta CSP (diretiva válida só por header; na meta gera mensagem no console).
   Arquivo externo (não inline) para não violar a CSP script-src 'self'. */
if (window.top !== window.self) {
  window.top.location = window.self.location;
}
