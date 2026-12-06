#!/usr/bin/env python3

import sys
from pathlib import Path
import re
import itertools

def config_buttons(path):
   buttons = []
   content = Path(path).read_text(encoding="utf-8")

   buttons = re.findall(r"\[([^\]]+)\]", content)

   return (buttons)

def multiply(value,selection):
   return(int(value) * int(selection.lstrip("*")))

def divide(value,selection):
    return(int(value) // int(selection.lstrip("/")))

def bksp(value):
      val = str(value)[:-1]
      return(str(val) if val else 0)

def transform(value,selection):
   left, right = selection.split("->", 1)
   return(str(value).replace(left, right))

def append(value,selection):
    v = str(value)
    s = str(selection)
    if v == "0":
        return s
    else:
        return v+s

def digitCheck(value):
   return(int(value)>9999)

def elfCalculator(value,selection):
      if "*" in selection:
         result = multiply(value,selection)
         if digitCheck(result): 
            return(value) 
         else: return(result)
      if "/" in selection:
         result = divide(value,selection)
         if digitCheck(result): 
            return(value) 
         else: return(result)
      if selection == 'bksp':
         result = bksp(value)
         if digitCheck(result): 
            return(value) 
         else: return(result)
      if selection == 'oct':
         result=oct(int(value)).removeprefix("0o")
         if digitCheck(result): 
            return(value) 
         else: return(result)
      if "->" in selection:
         result = transform(value,selection)
         if digitCheck(result): 
            return(value) 
         else: return(result)
      if int(selection) > 0:
         result = append(value,selection)
         if digitCheck(result): 
            return(value) 
         else: return(result)
      else:
         return("Button not configured or choice is invalid.")
    

def main():

   #Load button config
   path = sys.argv[1]
   buttons = config_buttons(path)

   starting_value = 0

   ###This is work I did to create a simple calculator interface before scaling up.
   #Display button config to user
   #print(f"Your starting value is: ",current_value, "Here are your button options: ",buttons)

   #Gather button selection
   #selection = input("Choose a button: ")

   #for button in buttons:
   #    selection = button
   #    print(elfCalculator(current_value,selection))

   #Find all potential products of the button config
   seen = {starting_value}
   frontier = [starting_value]
   while frontier:
      next_frontier = []
      for value in frontier:
         for button in buttons:
            result = int(elfCalculator(value, button))
            if result not in seen:
               seen.add(result)
               next_frontier.append(result)
      frontier = next_frontier

   print(len(seen), sum(seen))


if __name__ == '__main__':
    main()