const instalada=navigator.standalone||matchMedia('(display-mode: standalone)').matches;
const requiereInstalacion=/iPhone|iPod/.test(navigator.userAgent)&&!instalada;

if(requiereInstalacion&&document.currentScript.hasAttribute('data-juego')){
  location.replace('../');
}
