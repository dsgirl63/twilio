from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import openai
import os

app = Flask(_name_)

# Use environment variable for API key
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    incoming_msg = request.values.get('Body', '').strip()
    resp = MessagingResponse()
    msg = resp.message()

    if incoming_msg:
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",  # or gpt-3.5-turbo
                messages=[{"role": "user", "content": incoming_msg}]
            )
            reply = response['choices'][0]['message']['content']
        except Exception as e:
            reply = "Sorry, I couldn't process your message."
        msg.body(reply)
    else:
        msg.body("Please send a valid message.")

    return str(resp)
