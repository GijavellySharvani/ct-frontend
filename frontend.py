import gradio as gr
import requests
import os

FASTAPI_URL = "https://ct-backend-5gnx.onrender.com.com/chat"


def explain(code):

    if code.strip() == "":
        return "Please enter code."

    response = requests.post(
        FASTAPI_URL,
        json={"code": code}
    )

    if response.status_code != 200:
        return f"Error: {response.status_code}\n{response.text}"

    return response.json()["result"]


demo = gr.Interface(
    fn=explain,

    inputs=gr.Textbox(
        lines=18,
        label="Enter Python Code"
    ),

    outputs=gr.Textbox(
        lines=20,
        label="Explanation"
    ),

    title="AI Code Explainer",

    description="Explain Python code using Gemini AI + FastAPI + Gradio"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
