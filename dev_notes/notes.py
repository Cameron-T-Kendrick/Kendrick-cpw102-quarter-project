# re.sub() means to subsitute what ever is inside the () and fix a pattern and not just the text like .replace
# Ex. is "Restaurants\n/Dining\n-$70.25"   becomes   "Restaurants /Dining -$70.25"
# Then after that we have 
# .replace() which swaps one exact piece of text.
# Ex. Restaurants /Dining into Restaurants/Dining
# .endswith() is asking if the end of the text has the category name 
# .finditer scames through the entire text and finds spots that fit 
# and hands them back apart from .match(), which will hold onto 
# one line of text at a time.