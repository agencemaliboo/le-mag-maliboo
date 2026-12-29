Sources des scènes 3D (three.js 0.180, esbuild). Elles ne servent pas à publier un article : le résultat est déjà dans `mag/js/`.
Reconstruire : `npm i three@0.180 esbuild` puis
`npx esbuild entree-kiosque.js objet.js --bundle --splitting --format=esm --minify --outdir=../js --entry-names=[name] --chunk-names=[name]-[hash]`
`export.js` photographie les objets (images de `mag/objets/`).
