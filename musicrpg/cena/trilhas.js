/* Trilha por cena. Cada cena usa músicas de uma obra só. Ambientes: laços CC0 que já estão em ../sons/fx.
   ganho: nivela os arquivos, que foram gravados em volumes bem diferentes. */
(function (raiz) {
  const AMB = {
    serra:   {nome: 'Vento na serra',       arq: 'fs-405601', ganho: 5.1},
    vento:   {nome: 'Vento forte',          arq: 'vento-04',  ganho: 1.8},
    mar:     {nome: 'Navio e ondas',        arq: 'fs-483355', ganho: 2},
    costa:   {nome: 'Ondas na costa',       arq: 'fs-254125', ganho: 2.6},
    porto:   {nome: 'Porto',                arq: 'fs-500355', ganho: 1.4},
    taverna: {nome: 'Taverna cheia',        arq: 'fs-695295', ganho: 2},
    vila:    {nome: 'Rua e mercado',        arq: 'fs-578072', ganho: 1.6},
    noite:   {nome: 'Vila à noite',         arq: 'fs-459675', ganho: 1.5},
    lareira: {nome: 'Fogo aceso',           arq: 'fs-414767', ganho: 4.5},
    forja:   {nome: 'Forja',                arq: 'fs-474851', ganho: 4},
    caverna: {nome: 'Caverna com goteiras', arq: 'fs-636109', ganho: 2},
    floresta:{nome: 'Floresta de dia',      arq: 'fs-231537', ganho: 5.4},
    chuva:   {nome: 'Tempestade',           arq: 'fs-647422', ganho: 1.4}
  };
  const MUS = {
    jornada:  {nome: 'Journey of a Lifetime', obra: 'Frieren', ids: ['sSmK6-O-0gk', '2I0vfQ-v1J0', 'kn4i4jiZrks']},
    zoltraak: {nome: 'Zoltraak', obra: 'Frieren', ids: ['7S3eJG-8v_E']},
    malenia:  {nome: 'Malenia, Blade of Miquella', obra: 'Elden Ring', ids: ['W3SWV8tvu18', 'VB8JgUqPJmk']},
    gwyn:     {nome: 'Gwyn, Lord of Cinder', obra: 'Dark Souls', ids: ['3bqLGebDRIY', 'Nvv9w-UPuSY', '_vYtG_t1iFY']},
    hornet:   {nome: 'Hornet', obra: 'Hollow Knight', ids: ['7xkM8mWC4Kk']},
    tartaro:  {nome: 'Out of Tartarus', obra: 'Hades', ids: ['HGSYNERQzuk', '4pbaqJC5cng']},
    protetores:{nome: 'Protectors of the Earth', obra: 'Two Steps From Hell', ids: ['x5Q_TSNk-p4', 'ASj81daun5Q']},
    lapis:    {nome: 'Lapis Philosophorum', obra: 'Fullmetal Alchemist', ids: ['zVzAjjJ5Sfc', 'OaHfBOnmazg']},
    lagrimas: {nome: 'City of Tears', obra: 'Hollow Knight', ids: ['MJDn70jh1V0', 'tefRNESy4p0']},
    cristal:  {nome: 'Crystal Peak', obra: 'Hollow Knight', ids: ['DWKKsB0rD40']},
    zorba:    {nome: 'Zorba’s Dance', obra: 'Zorba, o Grego', ids: ['Xsen9Jh-TPo', '6CvVgTPygt0', 'nq0jE512XUk']}
  };
  /* reserva: se o YouTube não abrir a música, toca a próxima da lista. amb/av: ambiente e volume. mus/mv: música e volume (0 a 100). tom: cor na tela. */
  const CENAS = {
    estrada:  {nome: 'Na estrada',          amb: 'serra',   av: 55, mus: 'jornada',  mv: 45, tom: 'calma'},
    encontro: {nome: 'Alguém no caminho',   amb: 'serra',   av: 40, mus: null,       mv: 0,  tom: 'tensa'},
    luta:     {nome: 'Luta',                amb: 'serra',   av: 18, mus: 'malenia',  mv: 85, tom: 'luta', reserva: ['protetores', 'zoltraak']},
    chefe:    {nome: 'Grande inimigo',      amb: 'vento',   av: 15, mus: 'gwyn',     mv: 85, tom: 'luta', reserva: ['malenia', 'protetores']},
    depois:   {nome: 'Depois da luta',      amb: 'serra',   av: 60, mus: 'jornada',  mv: 35, tom: 'calma'},
    misterio: {nome: 'Lugar antigo',        amb: 'caverna', av: 50, mus: 'lagrimas', mv: 40, tom: 'tensa', reserva: ['cristal']},
    climax:   {nome: 'Momento decisivo',    amb: null,      av: 0,  mus: 'lapis',    mv: 75, tom: 'luta', reserva: ['protetores']},
    festa:    {nome: 'Festa',               amb: 'taverna', av: 40, mus: 'zorba',    mv: 55, tom: 'calma'},
    vila:     {nome: 'Na vila',             amb: 'vila',    av: 55, mus: null,       mv: 0,  tom: 'calma'},
    noite:    {nome: 'Noite',               amb: 'noite',   av: 55, mus: null,       mv: 0,  tom: 'calma'},
    casa:     {nome: 'Em casa',             amb: 'lareira', av: 55, mus: null,       mv: 0,  tom: 'calma'},
    forja:    {nome: 'Na forja',            amb: 'forja',   av: 50, mus: null,       mv: 0,  tom: 'calma'},
    taverna:  {nome: 'Taverna',             amb: 'taverna', av: 55, mus: null,       mv: 0,  tom: 'calma'},
    porto:    {nome: 'No porto',            amb: 'porto',   av: 55, mus: null,       mv: 0,  tom: 'calma'},
    mar:      {nome: 'No mar',              amb: 'mar',     av: 60, mus: null,       mv: 0,  tom: 'calma'},
    tempestade:{nome: 'Tempestade',         amb: 'chuva',   av: 60, mus: null,       mv: 0,  tom: 'tensa'},
    silencio: {nome: 'Silêncio',            amb: null,      av: 0,  mus: null,       mv: 0,  tom: 'nada'}
  };
  const T = {AMB, MUS, CENAS};
  if (typeof module !== 'undefined' && module.exports) module.exports = T; else raiz.TRILHAS = T;
})(typeof self !== 'undefined' ? self : this);
