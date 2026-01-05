import random
subjects = ["Shahrukh khan","CM Mamata Banerjee","PM Modi","A Kolkata's taxi","A Group of Monkeys","Auto rikshaw driver from Delhi","Kolkata's Parkstreet during Chritmas"]
actions = ["dances with","declares war","quarells all time","riding buffaloes","eats phuchka","orders","celebrates","sings with"]
places = ["at Nabanna","at Red Fort","a plate of Samosa","at Ganga Ghat","at Howrah Bridge","at Bomgaon Local","during IPL match"]
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)
    headline = f"BREAKING NEWS:  {subject} {action} {place} "
    print("\n"+headline)

    user_input = input("Do you want another headline? (Yes/no) : ").strip().lower()
    if user_input=="no":
        break 
print("\n Thanks for using the Fake News Headline Generator...")