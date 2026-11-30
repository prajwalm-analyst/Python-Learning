# Given raw_email = "   PrAjWaL.Analyst@Gmail.COM   ", clean it up, extract the username (everything before @) 
# and the domain (everything after @) without using .split(), and print both.

raw_email ="    PrAjWaL.Analyst@Gmail.COM   "
format1 = raw_email.strip()
format2 = format1.lower()


split_loc = format2.find("@") 
print("USer Name: " + format2[0:split_loc])
print("Domain: " +format2[split_loc+1:])
