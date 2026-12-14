# To Do List

## Algorithms to Develop

- Sharpening Algorithm

    * Scaling seems to be good for this

- Algorithm to detect and remove brightly colored radiation artifacts, as present in `.\17661-ImageSet\ImageSet\JNCE_2025127_72C00028_V01-mapprojected.png` when you zoom way in. They're usually only a pixel or so wide and a few long

    * They seem to be present in CMY colors...?

    * The yellow noise is also present just more hidden

    * The intensity of each pixel in a cluster varies a TON with no discernible relation to the ones beside it

- Algorithm to detect stripes and normalize all the color averages to about the same over a wide enough area. 

    * Edge detection is gonna be a challenge for this

    * Is it better to subtract to normalize, or better to divide? 

    * Clearly, voxelization is the best way to compute an average whiteness or darkness. But the edges of the voxels will need to be aligned with the edges of the stripes, or the averaging will be off

        + Perhaps I can just use smaller voxels, and trim large outliers from the mean?

        + I need a word to describe how white or black the image is...


## Non-Processing Functionality

- Interface for the user to call each of the various tools in order

    * ...Python file? 

    * JSON? YAML?

    * A _bunch_ of CLI flags in the correct order? 

    * Something else...?


## Extended Processing Functionality

- Add a general scale that applies to all colors at once