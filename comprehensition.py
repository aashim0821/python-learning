user=['aashim','admin','user','hacker','test']
hacker_name=[name.upper() for name in user if len(name) > 4 ]
print(hacker_name)