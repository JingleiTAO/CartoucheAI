# =============================================================================
#                                                                             #
#   roi_manager.py                                                            #
#   Physical units & title-block (ROI) location                              #
#                                                                             #
#   Purpose:                                                                  #
#       Locates title-block region using physical units (mm) and standard     #
#       A0–A4 positions; returns crop coordinates.                           #
#                                                                             #
#   Input:  Image (drawing) and/or PDF                                        #
#   Output: Title-block region coordinates (bbox / crop rect)                #
#                                                                             #
#   Required: OpenCV; PyMuPDF (for PDF-based location if needed)              #
#                                                                             #
# =============================================================================

