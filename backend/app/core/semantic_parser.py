# =============================================================================
#                                                                             #
#   semantic_parser.py                                                        #
#   Multi-candidate scoring & semantic parsing                                #
#                                                                             #
#   Purpose:                                                                  #
#       Uses regex, geometry, and context to separate fields (drawing number, #
#       design phase, date) and scores each candidate.                        #
#                                                                             #
#   Input:  OCR text and optional geometry/metadata                           #
#   Output: Structured metadata with scored candidates per field             #
#                                                                             #
#   Required: re (regex), NumPy                                               #
#                                                                             #
# =============================================================================

