# Bake real satellite tiles for the DÚO route: Sentinel-2 L2A true color (Earth Search STAC) + Copernicus DEM GLO-30 hillshade.
# Output per place: <id>.jpg (512x512 true color with hillshade), <id>.json (scene, date, cloud, elevation, attribution).
import json, sys, urllib.request, urllib.parse, numpy as np, rasterio
from rasterio.warp import transform_bounds, reproject, Resampling
from rasterio.windows import from_bounds
from PIL import Image
OUT = "/workspace/work/sat/out"; import os; os.makedirs(OUT, exist_ok=True)
PLACES = {  # lon, lat of the centre; half size in degrees (~11 km per 0.1°)
  "antigua": (-90.734, 14.557, 0.05), "atitlan": (-91.19, 14.69, 0.11), "zacapa": (-89.53, 14.97, 0.07),
  "quirigua": (-89.04, 15.27, 0.05), "livingston": (-88.75, 15.83, 0.06)}
N = 512
def stac(lon, lat, h):
    bbox = f"{lon-h},{lat-h},{lon+h},{lat+h}"
    q = urllib.parse.urlencode({"collections": "sentinel-2-l2a", "bbox": bbox, "limit": 30, "datetime": "2026-06-01T00:00:00Z/2027-01-02T00:00:00Z",
        "query": json.dumps({"eo:cloud_cover": {"lt": 15}}), "sortby": "-properties.datetime"})
    d = json.load(urllib.request.urlopen("https://earth-search.aws.element84.com/v1/search?" + q, timeout=60))
    # prefer the scene whose footprint covers the centre with the fewest clouds
    best = None
    for f in d["features"]:
        (x0, y0, x1, y1) = f["bbox"]
        if not (x0 <= lon - h and x1 >= lon + h and y0 <= lat - h and y1 >= lat + h): continue
        if best is None or f["properties"]["eo:cloud_cover"] < best["properties"]["eo:cloud_cover"]: best = f
    return best
def read_grid(url, lon, lat, h, bands=None):
    dst = np.zeros((len(bands) if bands else 1, N, N), dtype=np.float32)
    from rasterio.transform import from_bounds as tfb
    tr = tfb(lon - h, lat - h, lon + h, lat + h, N, N)
    with rasterio.Env(AWS_NO_SIGN_REQUEST="YES", GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR"):
        with rasterio.open(url) as src:
            for i, b in enumerate(bands or [1]):
                reproject(rasterio.band(src, b), dst[i], dst_transform=tr, dst_crs="EPSG:4326", resampling=Resampling.bilinear)
    return dst
def dem_url(lon, lat):
    la, lo = int(np.floor(lat)), int(np.floor(lon))
    tag = f"Copernicus_DSM_COG_10_N{la:02d}_00_W{abs(lo):03d}_00_DEM"
    return f"https://copernicus-dem-30m.s3.amazonaws.com/{tag}/{tag}.tif"
for pid in (sys.argv[1:] or PLACES):
    lon, lat, h = PLACES[pid]
    f = stac(lon, lat, h)
    if not f: print(pid, "no scene"); continue
    rgb = read_grid(f["assets"]["visual"]["href"], lon, lat, h, [1, 2, 3])
    z = np.zeros((N, N), np.float32)
    for la in {int(np.floor(lat - h)), int(np.floor(lat + h))}:
        for lo in {int(np.floor(lon - h)), int(np.floor(lon + h))}:
            try: z = np.maximum(z, read_grid(dem_url(lo + 0.5, la + 0.5), lon, lat, h)[0])
            except Exception as e: print(pid, "dem tile", la, lo, e)
    # hillshade (sun from NW, 45°); pixel size in metres
    px = (2 * h * 111320 * np.cos(np.radians(lat))) / N; py = (2 * h * 110540) / N
    gy, gx = np.gradient(z, py, px); slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    az, alt = np.radians(315), np.radians(45)
    hs = np.clip(np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect), 0, 1)
    img = np.transpose(rgb, (1, 2, 0)); img = np.clip((img - np.percentile(img, 1)) / (np.percentile(img, 99.5) - np.percentile(img, 1) + 1e-6), 0, 1)
    img = np.clip(img * (0.55 + 0.6 * hs[..., None]), 0, 1)
    Image.fromarray((img * 255).astype(np.uint8)).save(f"{OUT}/{pid}.jpg", quality=84)
    zi = np.clip(z, 0, None); zmax = float(zi.max()) or 1
    Image.fromarray((zi / zmax * 255).astype(np.uint8)).save(f"{OUT}/{pid}-z.png")
    meta = {"id": pid, "lon": lon, "lat": lat, "half_deg": h, "pixel_m": round(px * N / N, 1), "scene": f["id"], "datetime": f["properties"]["datetime"],
            "cloud": round(f["properties"]["eo:cloud_cover"], 2), "z_min_m": round(float(z.min())), "z_max_m": round(float(z.max())),
            "source_pixel_m": 10, "attribution": "Contains modified Copernicus Sentinel data " + f["properties"]["datetime"][:4] + " · Copernicus DEM GLO-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA"}
    json.dump(meta, open(f"{OUT}/{pid}.json", "w"), ensure_ascii=False, indent=1); print(pid, meta["scene"], meta["datetime"], meta["cloud"], meta["z_min_m"], meta["z_max_m"])
