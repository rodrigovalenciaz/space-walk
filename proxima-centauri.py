from lightkurve import search_lightcurve

# Replace this with star's name or TIC ID
target = ""

# Search and download the light curve
lc_collection = search_lightcurve("TIC 123456789", mission="TESS").download_all()
lc = lc_collection.stitch()

# Plot the light curve
lc.plot()