import json
import logging
import os
import sys
from typing import List

import openai
import requests
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from Validata_app.core.config import settings

router = APIRouter()
logger = logging.getLogger(__name__)

# Global OpenAI client reference - will be set during app startup
client = None


def get_openai_client():
    """Get OpenAI client with mock configuration by default."""
    try:
        return openai.OpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
        )
    except Exception as e:
        logger.error(f"Failed to create OpenAI client: {e!s}")
        return None


def call_ollama_directly(message: str, model: str) -> str:
    """Call Ollama API directly using requests."""
    if os.getenv("TESTING", "false").lower() == "true" or "pytest" in sys.modules:
        return "Mocked Ollama response"

    ollama_url = settings.OLLAMA_BASE_URL.replace("/v1", "")
    url = f"{ollama_url}/api/generate"
    payload = {
        "model": model,
        "prompt": message,
        "stream": False,
        "options": {"temperature": 0.7, "top_p": 0.9, "num_predict": 1024},
    }

    try:
        # Increase timeout to 5 minutes for large models
        response = requests.post(url, json=payload, timeout=300)
        response.raise_for_status()
        result = response.json()
        return result.get("response", "No response generated")
    except requests.exceptions.Timeout:
        logger.error("Ollama request timed out after 5 minutes")
        raise HTTPException(
            status_code=504, detail="Request timed out - please try with a shorter message"
        )
    except requests.exceptions.ConnectionError:
        logger.error(f"Could not connect to Ollama server at url: {str(url)}")
        raise HTTPException(status_code=503, detail="Ollama server is not available")
    except Exception as e:
        logger.error(f"Direct Ollama call failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Ollama API error: {str(e)}")


def call_ollama_streaming(message: str, model: str | None = None):
    """Stream responses from Ollama API, yielding each bit as it arrives."""
    if model is None:
        model = settings.OLLAMA_MODEL

    ollama_url = settings.OLLAMA_BASE_URL.replace("/v1", "")
    url = f"{ollama_url}/api/generate"
    payload = {
        "model": model,
        "prompt": message,
        "stream": True,
        "options": {"temperature": 0.7, "top_p": 0.9, "num_predict": 1024},
    }

    try:
        with requests.post(url, json=payload, timeout=300, stream=True) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if not line:
                    continue
                try:
                    chunk = json.loads(line.decode("utf-8"))
                except json.JSONDecodeError:
                    continue
                # Yield each partial “response” field as it arrives
                if "response" in chunk:
                    yield chunk["response"]
                if chunk.get("done", False):
                    break
    except requests.exceptions.Timeout:
        logger.error("Ollama streaming request timed out")
        raise HTTPException(
            status_code=504, detail="Request timed out - please try with a shorter message"
        )
    except requests.exceptions.ConnectionError:
        logger.error("Could not connect to Ollama server for streaming")
        raise HTTPException(status_code=503, detail="Ollama server is not available")
    except Exception as e:
        logger.error(f"Ollama streaming call failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Ollama streaming error: {e | str}")


class ChatRequest(BaseModel):
    session_id: str
    message: str


class ChatResponse(BaseModel):
    reply: str


class ModelInfo(BaseModel):
    id: str
    object: str = "model"
    created: int = 1640995200
    owned_by: str = "ollama"


class ModelsResponse(BaseModel):
    object: str = "list"
    data: List[ModelInfo]


@router.get("/v1/models", response_model=ModelsResponse)
def list_models():
    """OpenAI-compatible endpoint to list available models"""
    try:
        return ModelsResponse(
            data=[
                ModelInfo(
                    id=settings.OLLAMA_MODEL, object="model", created=1640995200, owned_by="ollama"
                )
            ]
        )
    except Exception as e:
        logger.error(f"Error listing models: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error listing models: {str(e)}")


@router.post("/chat/completions", response_model=ChatResponse)
def chat_completion(payload: ChatRequest):
    """Chat completion endpoint with OpenAI/Ollama integration and fallback."""
    logger.info(
        f"Received chat request for session {payload.session_id}: message='{payload.message}'"
    )

    # Try OpenAI client first
    client = get_openai_client()
    if client is not None:
        try:
            logger.info(
                f"Using OpenAI client with model {settings.OPENAI_MODEL} at url {settings.OPENAI_BASE_URL}"
            )
            response = client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[{"role": "user", "content": payload.message}],
            )
            reply = response.choices[0].message.content
            logger.info(f"OpenAI client success: {reply[:100] if reply else 'None'}... (truncated)")
            return ChatResponse(reply=reply or "No response generated")
        except Exception as e:
            logger.warning(f"OpenAI client failed, trying direct Ollama call: {str(e)}")

    # Fallback to direct Ollama API call
    try:
        logger.info(
            f"Using direct Ollama API call with model {settings.OLLAMA_MODEL} at url {settings.OLLAMA_BASE_URL}"
        )
        reply = call_ollama_directly(payload.message, settings.OLLAMA_MODEL)
        logger.info(f"Direct Ollama success: {reply[:100] if reply else 'None'}... (truncated)")
        return ChatResponse(reply=reply or "No response generated")
    except Exception as e:
        logger.error(f"Both OpenAI client and direct Ollama call failed: {str(e)}")
        raise HTTPException(
            status_code=503,
            detail=f"Chat service is not available - both OpenAI client and direct Ollama call failed: {str(e)}",
        )


@router.post("/chat/completions/stream", response_class=StreamingResponse)
def chat_stream(payload: ChatRequest):
    """Stream chat completions via SSE, trying OpenAI client first then Ollama."""

    def event_generator():
        # 1) Try OpenAI client in streaming mode (if it supports it)
        client = get_openai_client()
        if client is not None:
            try:
                # note: adjust API if your client uses a different signature
                stream = client.chat.completions.create(
                    model=settings.OLLAMA_MODEL,
                    messages=[{"role": "user", "content": payload.message}],
                    stream=True,
                )
                for chunk in stream:
                    delta = chunk.choices[0].delta.get("content")
                    if delta:
                        yield f"data: {delta}\n\n"
                return
            except Exception:
                logger.warning("OpenAI client streaming failed, falling back to Ollama")

        # 2) Fallback to Ollama streaming
        for piece in call_ollama_streaming(payload.message):
            yield f"data: {piece}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")
