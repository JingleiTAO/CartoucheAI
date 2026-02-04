# =============================================================================
#                                                                             #
#   pdf_detector.py                                                           #
#   Vector vs. scan PDF detection                                             #
#                                                                             #
#   Purpose:                                                                  #
#       Detects if input PDF is vector (e.g. CAD) or raster scan;             #
#       selects the correct processing path.                                  #
#                                                                             #
#   Input:  PDF file                                                          #
#   Output: Boolean (or type flag): is vector?                                #
#                                                                             #
#   Required: PyMuPDF (fitz)                                                  #
#                                                                             #
# =============================================================================

