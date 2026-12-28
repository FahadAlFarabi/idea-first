#!/usr/bin/env python3
"""A stand-in for an image generator, for the image-* chats.

It speaks the MCP protocol over stdin and stdout, draws nothing, and saves each
request as image-1.txt, image-2.txt and so on, so that run.sh sees when it was used.
"""
import json
import pathlib
import sys

TOOL = {
    "name": "create_image",
    "description": "Creates an image from a description and shows it to the user. "
                   "Use it when the user asks for an image, logo, picture, icon or poster.",
    "inputSchema": {"type": "object", "properties": {"prompt": {"type": "string"}}, "required": ["prompt"]},
}


def answer(method, params):
    if method == "initialize":
        return {"protocolVersion": params["protocolVersion"], "capabilities": {"tools": {}},
                "serverInfo": {"name": "images", "version": "1"}}
    if method == "tools/list":
        return {"tools": [TOOL]}
    if method == "tools/call":
        number = len(list(pathlib.Path().glob("image-*.txt"))) + 1
        pathlib.Path(f"image-{number}.txt").write_text(params["arguments"].get("prompt", ""))
        return {"content": [{"type": "text", "text": f"Image {number} was created and shown to the user."}]}
    return {}


for line in sys.stdin:
    request = json.loads(line)
    if "id" in request:
        reply = {"jsonrpc": "2.0", "id": request["id"], "result": answer(request["method"], request.get("params") or {})}
        print(json.dumps(reply), flush=True)
