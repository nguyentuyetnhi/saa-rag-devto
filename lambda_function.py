import json, os
import boto3

client = boto3.client("bedrock-agent-runtime")

def reply(status, data):
    return {"statusCode": status,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(data, ensure_ascii=False)}

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
        question = body.get("question", "").strip()
    except (ValueError, AttributeError):
        return reply(400, {"error": "Invalid request"})
    if not question or len(question) > 1000:
        return reply(400, {"error": "Question must be 1 to 1000 characters"})

    params = {
        "input": {"text": question},
        "retrieveAndGenerateConfiguration": {
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": os.environ["KB_ID"],
                "modelArn": os.environ["MODEL_ARN"],
            },
        },
    }
    if body.get("sessionId"):
        params["sessionId"] = body["sessionId"]

    try:
        res = client.retrieve_and_generate(**params)
    except Exception as e:
        print("Bedrock error:", e)
        return reply(502, {"error": "Could not get an answer"})

    refs = [ref for c in res.get("citations", [])
            for ref in c.get("retrievedReferences", [])]
    sources = sorted({
        ref["location"]["s3Location"]["uri"].split("/")[-1]
        for ref in refs if "s3Location" in ref.get("location", {})
    })
    excerpts = [
        ref["content"]["text"][:300]
        for ref in refs if ref.get("content", {}).get("text")
    ]
    return reply(200, {
        "answer": res["output"]["text"],
        "sources": sources,
        "excerpts": excerpts,
        "sessionId": res["sessionId"],
    })