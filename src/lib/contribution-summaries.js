// Display plain-language outcomes with the same records that carry their source links.
// Key by evidence so a new report or a filter can never inherit a different item's outcome.
const outcomes = [
  ['go.dev/cl/865945', 'Go now reads 24- and 32-bit BMP files with color tables.', 'Go ya lee imágenes BMP de 24 y 32 bits con tablas de colores.'],
  ['/opencv/opencv/pull/31108', 'Restored 16-bit BMP decoding in OpenCV 4.x and 5.x.', 'Restauré la lectura de imágenes BMP de 16 bits en OpenCV 4.x y 5.x.'],
  ['/FFmpeg/FFmpeg/issues/26304', 'Proposed a fix for WAV files decoded at the wrong bit depth.', 'Propuse corregir la profundidad de bits al leer ciertos archivos WAV.'],
  ['/Tencent/rapidjson/issues/2433', 'Proposed a fix so the parser reads 0e309 as zero.', 'Propuse que el analizador interprete 0e309 como cero.'],
  ['/py-pdf/pypdf/pull/3841', 'Fixed a crash while recovering damaged PDF files.', 'Corregí un fallo al recuperar archivos PDF dañados.'],
  ['/EsotericSoftware/kryo/pull/1284', 'Added size checks before allocating memory during deserialization.', 'Añadí comprobaciones de tamaño antes de reservar memoria al deserializar datos.'],
  ['/buger/jsonparser/pull/297', 'Distinguished out-of-range numbers from invalid JSON.', 'Distinguí los números fuera de rango de los errores de sintaxis en JSON.'],
  ['GHSA-mmmf-62v6-9v95', 'Reported a memory allocation flaw in the WOFF font reader.', 'Avisé de un fallo en la reserva de memoria al leer fuentes WOFF.'],
  ['/inikulin/parse5/releases/tag/v8.1.1', 'Parsing a 391 KB HTML file went from 23.7 seconds to 39 milliseconds.', 'El tiempo de análisis de un archivo HTML de 391 kB bajó de 23,7 segundos a 39 milisegundos.'],
  ['/J-F-Liu/lopdf/pull/503', 'Limited nesting depth to prevent crashes on deeply nested PDFs.', 'Limité la profundidad de anidamiento para evitar fallos al leer archivos PDF.'],
  ['/flamapy/z3_metamodel/pull/6', 'Fixed a calculation that rounded 13 ÷ 8 down to 1.', 'Corregí un cálculo que truncaba 13 ÷ 8 a 1.'],
];

export function summaryFor(record,locale) {
  const match = outcomes.find(([suffix]) => record.links.some(link => link.url.endsWith(suffix)));
  return match ? match[locale==='es'?2:1] : record.title;
}
