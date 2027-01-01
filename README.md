# SAA-C03 RAG Chatbot on AWS

A simple chatbot that answers questions from PDF study notes and shows its sources.

**Services:** Amazon S3, Bedrock Knowledge Bases, S3 Vectors, Amazon Nova 2 Lite, AWS Lambda, API Gateway

## Files

- `lambda_function.py`: receives a question and calls the Knowledge Base
- `index.html`: the chat page

## How to use

1. Create a Bedrock Knowledge Base and sync your documents.
2. Create a Lambda function with `lambda_function.py`. Set the `KB_ID` and `MODEL_ARN` environment variables, and allow its role to call Bedrock.
3. Create an HTTP API with the route `POST /chat` and connect it to Lambda.
4. In the API's CORS settings, allow the origin `http://localhost:8000`, the method `POST`, and the header `content-type`.
5. Replace `<your-api-id>` in `index.html` with your API ID.
6. Run `python3 -m http.server 8000` and open `http://localhost:8000`.

The API has no login, so do not share its URL. Delete the AWS resources when you finish.
