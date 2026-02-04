# =============================================================================
#                                                                             #
#   llm_client.py                                                             #
#   External LLM API client                                                   #
#                                                                             #
#   Purpose:                                                                  #
#       Calls external LLM (e.g. OpenAI GPT-4) to interpret OCR text and      #
#       context; parses and organizes metadata (project, drawing number).     #
#                                                                             #
#   Input:  OCR text and optional context                                    #
#   Output: Structured metadata (project name, drawing number, date, etc.)    #
#                                                                             #
#   Required: OpenAI API (or other LLM provider SDK)                          #
#                                                                             #
# =============================================================================

