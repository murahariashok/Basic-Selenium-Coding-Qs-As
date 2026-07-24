import re
html = '''
<a href="https://www.google.com">Google</a> 
<a href="https://github.com">GitHub</a>
'''

# pattern = '[a-z]{5}\:+[^"]+'
# x = re.findall(pattern,html)
# print(x)


# text = "dfreofjotjjrf infosys12a@gmail.com uhfureifer and murahariashok16@gmail.com "
# pattern = '[^\ ][a-zA-Z\d]+\@[a-zA-Z]{5}\.[a-zA-Z]{3}'
# x = re.findall(pattern,text)
# print(x)


text = '''
    Follow our leader Elon musk on twitter here: https://twitter.com/elonmusk, more information 
    on Tesla's products can be found at https://www.tesla.com/. Also here are leading influencers 
    for tesla related news,
    https://twitter.com/teslarati
    https://twitter.com/dummy_tesla
    https://twitter.com/dummy_2_tesla
    '''
# pattern = '[a-zA-Z\:]+\/\/[a-zA-Z\.]+\/[a-zA-Z\_\d]+ | [a-zA-Z\:]+\/\/[a-zA-Z\.]+\/' # todo: type your regex here

# pattern = '([a-zA-Z\:]+\/\/[a-zA-Z\.]+\/)([a-zA-Z\_\d])'

pattern = r'https://[^\s,]+'
print(re.findall(pattern, text))



text = '''
Tesla's gross cost of operating lease vehicles in FY2021 Q1 was $4.85 billion.
BMW's gross cost of operating vehicles in FY2021 S1 was $8 billion.
'''

pattern = 'FY([\d]+\s[A-Z])[^$]+\$([0-9\.]+)' # todo: type your regex here
matches = re.findall(pattern, text)
print(matches)

