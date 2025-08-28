 
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize speech recognizer and text-to-speech engine
listener=sr.Recognizer()
engine=pyttsx3.init()

def talk(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()



def take_command():
    try:
        with sr.Microphone() as source:
            listener.adjust_for_ambient_noise(source, duration=1)
            print("Listening...")
            audio = listener.listen(source, timeout=5, phrase_time_limit=5)
            command = listener.recognize_google(audio)
            command = command.lower()
            print(f"You said: {command}")
            return command
    except sr.UnknownValueError:
        talk("Sorry, I didn't catch that. Please type your command.")
        return input("Type your command: ").lower()
    except sr.RequestError:
        talk("Speech service is not working.")
        return input("Type your command: ").lower()
    except sr.WaitTimeoutError:
        talk("You didn't say anything. Please try again.")
        return ""

    
def search_web(query):
   def search_web(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    talk(f"Here are the search results for {query}.")

def run_assistant():
    talk("hello,i am your voice assistant. How can I help You ? ")

    while True:
        command =take_command()

        if command == "":
            continue

        # Feature 1: Greet on 'hello'
        elif "hello" in command:
            talk("Hello! Nice to meet you. How can I assist you today?")

        # Feature 2: Tell time
        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            talk(f"The current time is {current_time}.")

        # Feature 3: Tell date
        elif "date" in command:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            talk(f"Today's date is {current_date}.")

        # Feature 4: Search the web
        # elif "search" in command:
        #     talk("What do you want me to search for?")
        #      # Try voice, but fall back to text if needed
        #     search_query = take_command()
        #     if not search_query:
        #       search_query = input("Type search query: ").lower()

        #     if search_query:
        #       search_web(search_query)
        #     else:
        #      talk("No search query provided.")
        elif "search" in command:
          print("What do you want me to search for?")
          try:
            with sr.Microphone() as source:
             audio = sr.Recognizer.listen(source, timeout=5)
             query = sr.Recognizer.recognize_google(audio)
             print("Searching for:", query)
             webbrowser.open(f"https://www.google.com/search?q={query}")
          except:
           print("Couldn't capture your search query.")

        elif "open google" in command:
            talk("Opening Google.")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in command:
            talk("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")
           

 
        # Exit the assistant
        elif "bye" in command or "stop" in command or "exit" in command:
            talk("Goodbye! Have a great day.")
            break

        else:
            talk("I am not sure how to help with that yet.")
# Run the assistant
run_assistant()

