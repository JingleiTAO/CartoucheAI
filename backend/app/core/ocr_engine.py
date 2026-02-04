# =============================================================================
#                                                                             #
#   ocr_engine.py                                                             #
#   OCR engine (PaddleOCR)                                                    #
#                                                                             #
#   Purpose:                                                                  #
#       Extracts text from title-block image (project name, designer, date)   #
#       with mixed Chinese/English support.                                   #
#                                                                             #
#   Input:  Image (title-block region)                                        #
#   Output: Extracted text and optional position info                         #
#                                                                             #
#   Required: PaddleOCR, PaddlePaddle                                         #
#                                                                             #
# =============================================================================

