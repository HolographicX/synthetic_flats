import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter
from skimage.transform import resize

def make_fast_median_flat(input_fits, output_fits, kernel_size=51, downscale=8):
    """
    Create a synthetic flat using aggressive median filtering on a downscaled image for speed.

    Parameters
    ----------
    input_fits : str
        Path to input starless FITS (2D or 3D cube)
    output_fits : str
        Path to save synthetic flat
    kernel_size : int
        Median filter kernel size at downscaled resolution (must be odd)
    downscale : int
        Factor to downscale the image for faster processing
    """
    data = fits.getdata(input_fits).astype(np.float32)
    is_cube = data.ndim > 2

    if not is_cube:
        data = data[np.newaxis, :, :]
    
    nframes, ny, nx = data.shape
    flat_cube = np.empty_like(data)

    for i in range(nframes):
        print(f"Processing frame {i+1}/{nframes}...")
        # Downscale
        small = resize(data[i], (ny // downscale, nx // downscale),
                       order=1, mode='reflect', anti_aliasing=True)
        
        # Apply median filter at small scale
        small_filtered = median_filter(small, size=kernel_size, mode='reflect')
        
        # Upscale back to original size
        flat_up = resize(small_filtered, (ny, nx),
                         order=1, mode='reflect', anti_aliasing=False)
        
        # Normalize to median = 1
        flat_cube[i] = flat_up / np.median(flat_up)
    
    # Return 2D if input was 2D
    if not is_cube:
        flat_cube = flat_cube[0]

    fits.writeto(output_fits, flat_cube.astype(np.float32), overwrite=True)
    print(f"Synthetic flat saved to {output_fits}")

make_fast_median_flat("starless.fit", "synthetic_flat.fit", kernel_size=75, downscale=5)
