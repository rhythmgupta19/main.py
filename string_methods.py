a= "rhythm"
b= "rhythm","rishi","ridima"
c= "oriental  group  of  institute"
d= "Python is one  of the most  demanded  programming languages in the job market. Surprisingly, it is equally easy to learn and master  Python. This python tutorial for absolute beginners in Hindi series will focus on teaching you python concepts from the ground up"
e= "here we are  going   to perform   a python  operation and  i hope it will operate properly"
#stirngs are immutable
print(len (b))
print(len(a))
print(len(c))
print(len(d))
print(len(e))
print(e.upper())
print(e.lower())
print(d.upper())
print(d.lower())
# print(b.upper())
# 'tuple' object has no attribute 'upper'
# for runniing 'split' command make' b' as a comment+ b upper and b lower
# print(b.lower())
print(c.lower())
print(c.upper())
print(a.upper())
print(a.lower())
#strinns are immutable
 
# rstrip():
# strip remove trailling characters

r= "rhythm;;;;;;;;;;"
s= "rhythm////////"
t= "\\\ raj\\\\"
w="rhythm,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"
o="the overall performance of the student //////////////is good//////"

print(o.strip("//,"))
print(w.rstrip(","))
print(t.strip("\\"))
print(s.strip("//"))
print(r.rstrip(";"))

#replace():
# replace() method replace "all the occurance" string with another string.
j= "\\\\\\\\\\\rhtyhm,rhythm,\\\\rhythm,"
print (j.replace ("rhythm","raj"))
y="rhythm is a student of orintal group of technology.rhythm is a passonate singer and rhythm is angood guy ,rhythm want to become an engineer"
print(y.replace("rhythm","raj"))
v= "today i am able to do what i want to do ,today is a very special day about me . today is the great opportunity for me today iam not going college "
print(v.replace ("today",'tomoorow'))
python="python is a progaraming language it is the most used language in the field of app developing so i rhythm learn this language as my first programing language , the idea of learing this language is generated in my mind by one of my friend ,this launguage is easy to learn as "
print (python.replace ("the","a"))

#split
# the split method splits the given string at the specified instance and the returns the separated strings as list items
print(a.split(" "))
# print(b.split(" "))
# touple abject has no atribute "split"
print(c. split(" "))
print(d.split(" "))
print(e.split(" "))

# capitalize ()
# the capitalize method turns only the first character of the string to uppercae and the rest of other character of string are turned tp lowercase.The string has no effect if the first character is already uppercase
the = "bhai, ye toh classic post-sleeP exiStential crIsis lag rahi hai. TU so ke uth gaya hai, par dimag abhi neend mein hi hai — aur ye dono ka sync na hona is the real villain."
"Yahan kuch major reasons hain jo tujhe subah uthtE hi aalas auR low feel karwA rahe hain"
print (the. capitalize ())
print(d.capitalize())
print(e.capitalize())


# center method
# the center method aligns the string to the center as per the parameters given by the user.
#  w ecan also provide padding character. it will the rest of the fill character provided by the user

str1= "welcome to the console"
print (len(str1))
print(str1.center(239))
print(len(str1.center(239)))

str2="hello my name is rhythm and i am o good coder"
print (len(str2))
print(str2.center(477))
print(len(str2.center(477)))

str3="this is the tribute of rhythm"
print(len(str3))
print(str3.center(293))
print(len(str3.center(293)))

#  count method
# the count method returs the number of times the given value has occered within the given  string

str4="asnknsdlkvnldnlslnsaaaaaakskaslsaaaamamal"
countstr=str4.count ("a")
print (countstr)
print (str3.count("t"))
print (str2.count("o"))
print(y.count("rhythm"))

# endswith method()
# the endwith method cheaks if the string end with the given value.if yes then return true,else return fase

str5= "python for beginners////"
print(str5.endswith("//"))
print(str2.endswith("///"))
print(str3.endswith("##"))
print(str4.endswith("l"))
print(str1.endswith("e"))
print(a.endswith("h"))
print(d.endswith("p"))
print(e.endswith("y"))

# we can also even cheak for a value in btw the string by providing start and end indexposition.
#find method
#find method searches for the first occurane of the given value and return the index ,where it is present. if the given value is absent from the string then return -1"

str1= "he's name is ironman. he is a teammate of avengers"
print (str1.find("is"))
print (str1.find("ironman"))
print(str2.find("rhythm"))
print(str2.find("coder"))
print(str3.find("find"))
print(str3.find("rhythm"))
print(str4.find("fire"))
print(str3.find("back"))
print(str5.find("pyhton"))
print(str4.find("no"))
print(str3.find("beginners"))
print(str2.find("demand"))
print(str1.find("master"))
print(str5.find("job"))
print(str1.find("concepts"))
print(y.find("orintal"))

# index method
# the index method searches for the first occurance of the given value and returns the index where it is pressent.if given value is absent from the string then raise an exception
# this is same as find method

# isalnumz():
# the isalunm method returns true only if the entire string only consist of A-Z,a-z,0-9,.If any other character or panctuation are present,then it returns false
print(str1.isalnum())
print(str2.isalnum())
print(str3.isalnum())
print(str4.isalnum())
print(str5.isalnum())
str6="WelocomeToTheConsole"
str7="WelocomeToTheConsole123"
print(str6.isalnum())
print(str7.isalnum())

# isalpha():
# the isalpha method returns true only if the entire string only consist of A-Z,a-z,.If any other character or panctuation are present,then it returns false
print(str1.isalpha())
print(str2.isalpha())
print(str3.isalpha())
print(str4.isalpha())
print(str5.isalpha())
str6="WelocomeToTheConsole"
str7="WelocomeToTheConsole123"
print(str6.isalpha())
print(str7.isalpha())


# islower method():
# the is lower method returns true if all character in the string are lower case,else it returns true

print(str1.islower())
print(str2.islower())
print(str3.islower())
print(str4.islower())
print(str5.islower())
str7="WELOCOMETOTHECONSOLEOFTHEPYHTON"
print(str7.islower())
str8="welocomeToTheConsole"
print(str8.islower())


# isprintable():
# the isprintable method returns true if all the character in the string are printable,else it returns false
print(str1.isprintable())
print(str2.isprintable())
print(str3.isprintable())
print(str4.isprintable())
print(str5.isprintable())
str7="WELOCOMETOTHECONSOLEOFTHEPYHTON"
print(str7.isprintable())
str8="welocomeToTheConsole\n"
str9="welocomeToTheConsole\t"
str10="welocomeToTheConsole\r"
print(str8.isprintable())
print(str9.isprintable())
print(str10.isprintable())


# isspace():
# the isspace method returns true if all the character in the string are space,else it returns false
print(str1.isspace())
print(str2.isspace())   
print(str3.isspace())
print(str4.isspace())
# although str5 is not a space but it has some space in it
print(str5.isspace())
alt2= "                  "   #using space
print(alt2.isspace())
alt3= "\t\t\t\t\t\t\t"   #using tab
print(alt3.isspace())
alt4= "\n\n"
# \t\t\t\t\t\t"   #using new line
print(alt4.isspace())
alt5= "\r\r\r\r\r\r\r"   #using carriage return
print(alt5.isspace())
alt6= "\v\v\v\v\v\v\v"   #using vertical tab
print(alt6.isspace())
alt7= "\f\f\f\f\f\f\f"   #using form feed
print(alt7.isspace())
alt8= "\a\a"   #using alert
print(alt8.isspace())
# \a\a\a\a\a"   #using alert


# istitle():
# the istitle () returns true only if the first letter of each word of the string is capitalized,else it returns false
print(str1.istitle())
print(str2.istitle())
print(str3.istitle())
print(str4.istitle())
print(str5.istitle())
alt3= "Welocome To The Console"
print(alt3.istitle())

# isupper():
# the isupper method returns true if all character in the string are upper case,else it returns true
print(str1.isupper())
print(str2.isupper())
print(str3.isupper())
print(str4.isupper())
print(str5.isupper())
str7="welocomeToTheConsoleOFTHEPYHTON"
print(str7.isupper())
str8="WELOCOMETOTHECONSOLE"
print(str8.isupper())



# startswith():
# the startswith method cheaks if the string start with the given value.if yes then return true,else return fase
print(str1.startswith("he"))
print(str2.startswith("rhythm"))
print(str3.startswith("find"))
print(str4.startswith("fire"))
print(str5.startswith("pyhton"))
print(str1.startswith("master"))
print(str2.startswith("demand"))
print(str3.startswith("beginners"))
print(str4.startswith("no"))
print(str5.startswith("job"))
print(str1.startswith("concepts"))
print(str2.startswith("rhythm"))
alt5=("hello this is rhythm gupta")
print(alt5.startswith("hello"))
print(alt5.startswith("rhythm"))
print(alt5.startswith("this"))

# swapcase():
# the swapcase method converts all the upper case character to lower case and all the lower case character to upper case
print(str1.swapcase())
print(str2.swapcase())
print(str3.swapcase())
print(str4.swapcase())
print(str5.swapcase())
str7="WELOCOMETOTHECONSOLEOFTHEPYHTON"
print(str7.swapcase())
str8="welocomeToTheConsole"
print(str8.swapcase())
print(alt5.swapcase())
print(alt3.swapcase())


# title():
# the title method converts the first letter of each word to upper case and the rest of the character to lower case
print(str1.title())
print(str2.title())
print(str3.title())
print(str4.title())
print(str5.title())
str7="WELOCOMETOTHECONSOLEOFTHEPYHTON"
print(str7.title())
str8="welocomeToTheConsole"
print(str8.title())
print(alt5.title())
print(alt3.title())







