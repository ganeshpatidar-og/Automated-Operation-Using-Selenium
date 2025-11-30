import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import tkinter as tk
from tkinter import scrolledtext
from selenium.webdriver import ActionChains #used for hovering action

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
      self.instructions = tk.Label(self.root, text="Enter 1 to login to Instagram "
                                                   "2 to search on Wikipedia "
                                                   "3 FOR CMS Login")
      self.instructions.pack(padx=10, pady=10)

   def run_command(self):
      command = self.entry.get()
      self.text_area.insert(tk.END, f"> {command}\n")
      self.entry.delete(0, tk.END)
      if command == "1":
        self.instagram_login()
      elif command == "2":
        self.ask_wikipedia_search()
      elif command == "3":
        self.Cms_login()
      else:
        self.text_area.insert(tk.END, "Invalid command. Please enter 1 for Instagram or 2 for Wikipedia.\n")
      self.ask_again()

   def instagram_login(self):
      usrname = "test_t2_mini"
      pswrd = "manyanehalt2"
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

   def Cms_login(self):
       driver = webdriver.Chrome()
       driver.get("https://cms2.ipsacademy.net/Login")
       time.sleep(2)
       driver.maximize_window()
       # ye niche bala varibale hai jisme ham locate krenge link wale html elementko
       location_of_link = driver.find_element(By.TAG_NAME, "a")
       location_of_link.click()
       time.sleep(2)  # ab apan 2 sec ke liye clicl krne ke badd website pr rukenge

       # ab computer code ki field ko locate krke send keys mai computer code denge
       driver.find_element(By.NAME, "computer_code").send_keys("59033")
       time.sleep(2)
       driver.find_element(By.NAME, "password").send_keys("26-01-2004")
       time.sleep(2)
       driver.find_element(By.CLASS_NAME, "login-button").click()
       time.sleep(3)

       # apllying hovering,Xpath isliye lia kyuki na id tha na name
       mst = driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div/nav/ul/li[6]/a')

       hover_obj = ActionChains(driver)
       hover_obj.move_to_element(mst).perform()  # uncomment this two line to hover feature
       time.sleep(1)
       mst.click()
       time.sleep(2)

       # going to home page of cms after login
       driver.get("https://cms2.ipsacademy.net/Student")
       time.sleep(2)

       # now we will go to the drop down where logout appear
       drop_down_ = driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div[2]/div[2]/ul/li/a/div/i[1]')
       drop_down_.click()
       time.sleep(2)

       # now clicking logout button
       log_out = driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div[2]/div[2]/ul/li/ul/li[3]/a')
       hover_obj.move_to_element(log_out).perform()  # isse uncomment kr doge to hover hone lgega on logout
       time.sleep(1)
       log_out.click()

       time.sleep(2)
       driver.quit()
       self.text_area.insert(tk.END, "CMS login successful.\n")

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
                                    "PRESS 1 FOR INSTAGRAM LOGIN"
                                    "2 FOR WIKIPEDIA SEARCH"
                                    "3 FOR cms Login\n")
      self.entry.focus_set()

if __name__ == "__main__":
   root = tk.Tk()
   console_gui = ConsoleGUI(root)
   root.mainloop()