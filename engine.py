import random
import time
import os
from colorama import Fore, Back, Style, init

init(autoreset=True)

#Main class for the interrogation system
class impople:

    #Initialize the interrogation system with default values and questions
    def __init__(self):
        self.name = "IMPOPLE"
        self.desc = "An experiment in human logic."
        self.suspicion = 0
        self.answers = {}

        #List of questions for the interrogation process
        self.questions = [
            "What is the opposite of opposite?",
            "What colour is a mirror?",
            "Can you think about thinking without thinking?",
            "If you forget something, how do you know you forgot it?",
            "What was the first thing you ever thought about?",
            "If you expect the unexpected, is it unexpected?",
            "Can you prove that you are not dreaming?",
            "What is the last number?",
            "If nothing is impossible, can something be impossible?",
            "How do you know your memories are real?",
            "Can you explain what nothing looks like?",
            "If you are waiting for nothing, what are you waiting for?",
            "Can you make a decision without deciding?",
            "What happens if you try to surprise yourself?",
            "If you know everything, do you know what you do not know?",
            "Can you think of a new colour?",
            "What were you doing before you started doing it?",
            "If time stops, how long does it stop for?",
            "Can you be completely certain about anything?",
            "Why is your answer your answer?",
            "Did you actually understand any of these questions?"
        ]

        #Messages to display after each answer
        self.messages = [
            "I expected that answer.",
            "You took longer than anticipated.",
            "That response raises more questions.",
            "You believe you understand the question.",
            "Continue. We are not finished.",
            "Interesting. Very interesting.",
            "Your answer has been recorded.",
            "I wonder if you believe yourself."
        ]

    #Display a line of characters for formatting
    def line(self, char="=", length=55):
        print(Fore.RED + char * length)

    #Display the header for the interrogation system
    def header(self):
        os.system("cls" if os.name == "nt" else "clear")

        print(Fore.RED + Style.BRIGHT)
        self.line("=", 55)
        print("              I M P O P L E")
        print("          LOGIC INTERROGATION SYSTEM")
        self.line("=", 55)

        print(Fore.LIGHTBLACK_EX + "  VERSION 1.0  |  SESSION ACTIVE")
        print(Fore.LIGHTBLACK_EX + "  SUBJECT STATUS: UNDER ANALYSIS")
        self.line("-", 55)

    #Loading animation for the interrogation process
    def loading(self, message):
        print(Fore.RED + f"\n[ SYSTEM ] {message}")

        for i in range(21):
            bar = "█" * i + "░" * (20 - i)
            print(
                Fore.RED + f"\r[ {bar} ] {i * 5}%",
                end="",
                flush=True
            )
            time.sleep(0.025)

        print("\n")

    #Analyze the user's answer and adjust suspicion score accordingly
    def analyse_answer(self, answer):

        answer = answer.lower().strip()

        if answer in ["1", "yes", "no", "idk", "i don't know"]:
            self.suspicion += 2
            print(Fore.RED + "[ ANALYSIS ] Predictable response.")

        elif len(answer) < 4:
            self.suspicion += 1
            print(Fore.YELLOW + "[ ANALYSIS ] Insufficient response.")

        else:
            print(Fore.GREEN + "[ ANALYSIS ] Response recorded.")

        print(
            Fore.LIGHTBLACK_EX +
            "[ IMPOPLE ] " + random.choice(self.messages)
        )

    #Questioning process
    def qes(self):

        self.answers.clear()
        self.suspicion = 0

        for number, question in enumerate(self.questions, start=1):

            print()
            self.line("-", 55)

            progress = int((number / len(self.questions)) * 20)
            bar = "█" * progress + "░" * (20 - progress)

            print(
                Fore.RED +
                f"  QUESTION {number:02}/{len(self.questions)}"
            )

            print(
                Fore.LIGHTBLACK_EX +
                f"  PROGRESS [{bar}] {number}/{len(self.questions)}"
            )

            print()
            print(Fore.WHITE + Style.BRIGHT + question)

            answer = input(Fore.CYAN + "\n  >>> " + Style.RESET_ALL)

            if answer.lower().strip() == "exit":
                print(Fore.YELLOW + "\n[ IMPOPLE ] Session terminated.")
                return False

            self.answers[number] = answer

            print()
            self.analyse_answer(answer)

            time.sleep(0.4)

        return True

    #Final assessment and verdict
    def verdict(self):

        print()
        self.line("=")

        print(Fore.RED + Style.BRIGHT)
        print("                 FINAL ASSESSMENT")

        self.line("=")

        if self.suspicion >= 25:
            classification = "HIGHLY PREDICTABLE"
            colour = Fore.RED

        elif self.suspicion >= 15:
            classification = "QUESTIONABLE"
            colour = Fore.YELLOW

        elif self.suspicion >= 8:
            classification = "UNUSUAL"
            colour = Fore.MAGENTA

        else:
            classification = "UNREADABLE"
            colour = Fore.GREEN

        print()
        print(Fore.WHITE + "  SUBJECT CLASSIFICATION:")
        print(colour + Style.BRIGHT + f"  >>> {classification}")

        print()
        print(
            Fore.WHITE +
            f"  SUSPICION SCORE: {self.suspicion}"
        )

        print()
        self.line("-")

        endings = [
            "You have answered. But have you understood?",
            "Your answers are interesting. Your logic is questionable.",
            "The interrogation is complete. The analysis is not.",
            "You may leave. Your answers remain."
        ]

        print(Fore.RED + Style.BRIGHT)
        print("  [ IMPOPLE ] " + random.choice(endings))

        self.line("=")
    
    #Run the interrogation process
    def run(self):

        self.header()

        print(Fore.WHITE + "\n  " + self.desc)

        print(Fore.LIGHTBLACK_EX)
        print("  This programme analyses your answers.")
        print("  Type 'exit' at any question to terminate.")

        self.loading("INITIALISING INTERROGATION")

        print(Fore.RED + Style.BRIGHT + "  SUBJECT DETECTED.")
        time.sleep(0.8)

        print(Fore.LIGHTBLACK_EX + "\n  Beginning questioning...")
        time.sleep(1)

        completed = self.qes()

        if completed:
            self.loading("GENERATING FINAL ASSESSMENT")
            self.verdict()

        print(Fore.LIGHTBLACK_EX + "\n  Press ENTER to close.")
        input()
    