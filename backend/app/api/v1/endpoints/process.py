# =============================================================================
#                                                                             #
#   process.py                                                                #
#   Streamlit / frontend API route                                            #
#                                                                             #
#   Purpose:                                                                  #
#       Handles frontend requests: drawing upload, analysis; returns results. #
#       Document parsing is done 100% via cloud API (no local PaddleOCR).     #
#                                                                             #
#   Input:  Frontend requests (drawing file upload, analysis request)         #
#   Output: Processing results (JSON or Excel catalog)                       #
#                                                                             #
#   Required: FastAPI, Pydantic, httpx; API key in backend/.env               #
#                                                                             #
# =============================================================================

import os
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv

# Load .env: backend/.env (primary), then project root .env. API key lives in backend/.env.
_here = Path(__file__).resolve().parent
_backend_dir = _here.parent.parent.parent.parent  # CartoucheAI/backend/
_root_dir = _backend_dir.parent                   # CartoucheAI/
for _env_path in (_backend_dir / ".env", _root_dir / ".env"):
    if _env_path.exists():
        load_dotenv(_env_path, override=True)
        break

# Cloud API config — 全部上云，不加载任何本地模型
# 可选：PaddleOCR 官网 API (https://www.paddleocr.com) 或 SiliconFlow 等
OCR_API_BASE_URL = os.getenv("OCR_API_BASE_URL", "https://api.siliconflow.cn/v1")
OCR_API_KEY = os.getenv("OCR_API_KEY") or os.getenv("OPENAI_API_KEY")
OCR_API_MODEL = os.getenv("OCR_API_MODEL", "PaddlePaddle/PaddleOCR-VL")


def parse_document_cloud(image_url: str) -> list[dict[str, Any]]:
    """
    Call cloud document-parsing API (e.g. PaddleOCR-VL on SiliconFlow or PaddleOCR 官网).
    No local PaddleOCR or PP-DocLayout — avoids macOS Intel / strides errors.
    """
    if not OCR_API_KEY:
        return [{
            "error": "OCR_API_KEY or OPENAI_API_KEY not set. Add one line to backend/.env or project root .env: OPENAI_API_KEY=your_key",
        }]

    # OpenAI-compatible vision API (e.g. SiliconFlow PaddleOCR-VL)
    payload = {
        "model": OCR_API_MODEL,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Parse this document and return structured text/layout."},
                    {"type": "image_url", "image_url": {"url": image_url}},
                ],
            }
        ],
        "max_tokens": 4096,
    }
    headers = {"Authorization": f"Bearer {OCR_API_KEY}", "Content-Type": "application/json"}

    with httpx.Client(timeout=60.0) as client:
        resp = client.post(
            f"{OCR_API_BASE_URL.rstrip('/')}/chat/completions",
            json=payload,
            headers=headers,
        )
        resp.raise_for_status()
        data = resp.json()

    choices = data.get("choices", [])
    if not choices:
        return [{"error": "Empty response from OCR API", "raw": data}]

    content = choices[0].get("message", {}).get("content") or ""
    return [{"content": content, "raw": data}]


if __name__ == "__main__":
    # Optional: quick test when run as script (set OCR_API_KEY in backend/.env)
    test_url = "https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/paddleocr_vl_demo.png"
    print("Calling cloud OCR API (no local model)...")
    result = parse_document_cloud(test_url)
    for r in result:
        print(r.get("content", r))
