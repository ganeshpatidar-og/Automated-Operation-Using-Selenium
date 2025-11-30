import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import tkinter as tk
from tkinter import scrolledtext

class ConsoleGUI:
   def __init__(self, root):
      self.root = root
      self.root.title("AUTOMATED OPERATION APP GUI")
      self.text_area = scrolledtext.ScrolledText(self.root, width=80, height=20)
      self.text_area.pack(padx=10, pady=10)
      self.entry = tk.Entry(self.root, width=80)
      self.entry.pack(padx=10, pady=10)
      self.button = tk.Button(self.root, text="Run", command=self.run_command)
      self.button.pack(padx=10, pady=10)
      self.instructions = tk.Label(self.root, text="Enter 1 to login to Instagram or 2 to search on Wikipedia")
      self.instructions.pack(padx=10, pady=10)

   def run_command(self):
      command = self.entry.get()
      self.text_area.insert(tk.END, f"> {command}\n")
      self.entry.delete(0, tk.END)
      if command == "1":
        self.instagram_login()
      elif command == "2":
        self.ask_wikipedia_search()
      else:
        self.text_area.insert(tk.END, "Invalid command. Please enter 1 for Instagram or 2 for Wikipedia.\n")
      self.ask_again()

   def instagram_login(self):
      usrname = "tarun._.021"
      pswrd = "Kalwe@07"
      driver = webdriver.Chrome()
      url = "https://www.instagram.com/"
      driver.get(url)
      time.sleep(2)
      username_input = driver.find_element(By.NAME, "username")
      username_input.send_keys(usrname)
      time.sleep(2)
      username_input2 = driver.find_element(By.NAME, "password")
      username_input2.send_keys(pswrd)
      time.sleep(2)
      username_input2.submit()
      time.sleep(20)
      self.text_area.insert(tk.END, "Instagram login successful.\n")

   def ask_wikipedia_search(self):
      self.text_area.insert(tk.END, "Whom do you want to search on Wikipedia?\n")
      self.entry.focus_set()
      self.button.config(command=self.wikipedia_search)

   def wikipedia_search(self):
      wiki_prompt = self.entry.get()
      self.text_area.insert(tk.END, f"Searching for '{wiki_prompt}' on Wikipedia...\n")
      time.sleep(1)
      driver = webdriver.Chrome()
      url = "https://www.wikipedia.org/"
      driver.get(url)
      ID_of_search = "searchInput"
      search_element = driver.find_element(By.ID, ID_of_search)
      time.sleep(2)
      search_element.send_keys(wiki_prompt)
      time.sleep(2)
      search_element.submit()
      time.sleep(13)
      self.text_area.insert(tk.END, "Wikipedia search complete.\n")
      self.button.config(command=self.run_command)

   def ask_again(self):
      self.text_area.insert(tk.END, "Do you want to repeat the task? "
                                    "PRESS 1 FOR INSTAGRAM LOGIN AND 2 FOR WIKIPEDIA SEARCH\n")
      self.entry.focus_set()

if __name__ == "__main__":
   root = tk.Tk()
   console_gui = ConsoleGUI(root)
   root.mainloop()