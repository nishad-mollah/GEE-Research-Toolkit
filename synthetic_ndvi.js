// Google Earth Engine Code Editor example with constant synthetic bands.
var bands = ee.Image.constant([0.6, 0.2]).rename(['nir', 'red']);
var ndvi = bands.normalizedDifference(['nir', 'red']).rename('ndvi');
var demoPoint = ee.Geometry.Point([0, 0]);
print('Synthetic NDVI', ndvi.reduceRegion({
  reducer: ee.Reducer.first(),
  geometry: demoPoint.buffer(500),
  scale: 100,
  maxPixels: 1000
}));
