###  Nomad: The AI Travel Agent

![img](a2ui.jpg)

#### "Build an app that designs itself."

This is a simple project that uses Generative UI. Usually, when you build an app, you have to code every single button and screen yourself. In this project, we don't do that. We ask an AI to invent the interface for us in real-time!

If you type "Trip to Goa," the AI decides to show you a beach packing list. If you type "Trip to Himalayas," it automatically switches to show winter gear.

### Prerequisites

Before starting, make sure you have these installed on your laptop:

- Python (Version 3.8 or higher).


- A Groq API Key (It is FREE and very fast).

    - Go to `console.groq.com`.

    - Login and click "Create API Key".

    - Copy that key and keep it safe!

#### Installation
```
#  git clone https://github.com/yourusername/A2UI.git
2.  cd a2ui
3. pip install -r requirements.txt
4. export GROQ_API_KEY="gsk_your_actual_key_here"
5. python server.py
```
Open the App:

Go to your browser and open:  http://localhost:5000

#### How to Use

1. You will see a search bar.

2. Type a destination. Examples:

   - "Weekend trip to Bangalore"

    - "Camping in Manali"

   -  "Business trip to New York"

3. Press Enter or click GO.

Wait 1-2 seconds... and watch the UI magically appear!

Click the "Copy" button at the bottom to save your list.

#### Troubleshooting 

1. "It says 'Failed to fetch' or 'Network Error'"

    - This means your Python server is not running. Go back to the terminal and make sure python server.py is active.

2. "It says 'API Key not found'"

    - You forgot to set the environment variable. Try pasting the key directly in server.py for a quick fix.

3. "The screen is blank after I search"

    - Check your terminal. If Python shows an error, read it. If Python says "200 OK", check the browser Console (F12) for JavaScript errors.