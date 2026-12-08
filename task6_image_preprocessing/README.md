# Task 6 - Image Formats and Preprocessing Walkthrough

Gopal Reddy | Volador Aerospace internship | 08 December 2026

## 1. Objective and scope

I studied image formats, resizing, colour conversion and normalization through standalone C++ exercises using a local sample named Computer_Mouse.jpg. The work was conducted outside the application repository. No operational application testing or detector integration was performed.

## 2. Environment and input

Ubuntu 22.04.5 LTS under WSL2; GCC/G++ 11.4.0; C++17; OpenCV 4.5.4. The C++ environment check compiled and executed successfully. Python 3.10.12 was used for initial image inspection in an isolated environment.

| Input property | Measured value |
| --- | --- |
| Format | JPEG |
| Dimensions | 800 x 701 |
| Channels / depth | 3 / 8 bits per channel |
| Size | 361,303 bytes |
| Aspect ratio | 1.1412 |

## 3. Image format comparison

I decoded the sample and saved it in five formats, then checked the decoded dimensions, type and maximum absolute pixel difference against the decoded input.

| Format | Bytes | Max difference | Equal pixels |
| --- | --- | --- | --- |
| JPEG | 181,823 | 17 | No |
| PNG | 887,886 | 0 | Yes |
| WebP | 638,422 | 0 | Yes |
| BMP | 1,682,454 | 0 | Yes |
| TIFF | 945,784 | 0 | Yes |

All five conversions passed. WebP was the smallest pixel-preserving output in this experiment. JPEG re-encoding changed pixel values; lossless conversion cannot recover information already lost in the source JPEG.

## 4. Image resizing

I compared fixed dimensions, proportional resizing and thumbnail generation. PNG outputs were reloaded and verified against their calculated pixel values.

| Method | Dimensions | Aspect ratio | Pixels |
| --- | --- | --- | --- |
| Original | 800 x 701 | 1.1412 | 560,800 |
| Fixed | 400 x 400 | 1.0000 | 160,000 |
| Proportional | 400 x 351 | 1.1396 | 140,400 |
| Thumbnail | 200 x 175 | 1.1429 | 35,000 |

All three outputs passed. Fixed resizing changed the aspect ratio; proportional resizing preserved it approximately, subject to integer rounding. The thumbnail reduced the pixel count by 93.76%.

## 5. Colour conversion

I reviewed BGR and RGB channel ordering and grayscale representation. The BGR-to-RGB-to-BGR round trip had a maximum pixel difference of zero. The grayscale PNG retained the 800 x 701 dimensions with one 8-bit channel. Grayscale conversion does not preserve original colour information.

## 6. Pixel normalization

I scaled grayscale intensity values from unsigned 8-bit integers to 32-bit floating-point values using division by 255. The measured range changed from 0-255 to 0-1; the sample pixel changed from 160 to 0.627451. Restoring the values to 8-bit integers produced zero maximum pixel difference. The grayscale and restored PNG files were byte-for-byte identical. Floating-point values were verified in memory, not saved as a separate floating-point image.

## 7. Consolidated verification

| Check | Result |
| --- | --- |
| Standalone programs | 5 of 5 passed |
| Generated images | 10 files |
| Failed programs / exit status | 0 / 0 |
| Original JPEG checksum | Unchanged |
| Restored grayscale integrity | PASS |
| Workspace isolation | PASS |

Repeat execution used existing compiled executables; a fresh-environment rebuild was not performed.

## 8. Local source inventory

| Source file | Purpose |
| --- | --- |
| cpp_environment_check.cpp | Compiler and library verification |
| image_format_comparison.cpp | Format and pixel comparison |
| image_resizing.cpp | Image size comparison |
| image_colour_conversion.cpp | Colour representation review |
| image_normalization.cpp | Grayscale intensity scaling |

## 9. Evidence and repository status

The recorded terminal logs include image_format_comparison.txt, image_resizing_verification.txt, colour_conversion_verification.txt, image_normalization_verification.txt, final_reproducibility_verification.txt and final_image_integrity_verification.txt. The final repeat run reported five successful programs and no failures.

Fork: https://github.com/Gopaldr/Volador-warcase. Branch: git-documentation-practice. The pre-submission tracked working tree and staging area were clean at commit 3214063. An unrelated untracked metadata file was left untouched. Task 6 has not yet been committed or pushed.

## 10. Conclusion and limitations

I completed the standalone practical review of image formats, resizing, colour representation and normalization, and verified output integrity. Results apply to the selected sample and encoding settings, not all images. The photograph itself was not independently inspected in this report; redistribution rights and permission to include standalone C++ source in the documentation branch remain unconfirmed. This walkthrough documents the local exercise, not validation of the existing application preprocessing implementation.

## 11. Supporting documentation

- [Final technical report with execution evidence](Task_6_Final_Improved_Report.pdf)
- [Recorded verification evidence](evidence/)
