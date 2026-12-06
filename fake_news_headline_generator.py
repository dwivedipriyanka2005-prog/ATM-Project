import random 
subjects = [
    "Virat Kohli",
    "Rohit Sharma",
    "MS Dhoni",
    "Cristiano Ronaldo",
    "Lionel Messi",
    "Neeraj Chopra",
    "Hardik Pandya",
    "Jasprit Bumrah",
    "Sunil Chhetri",
    "A cricket team from Bhopal",
    "A football fan",
    "An unknown rookie player",
    "The Indian cricket team",
    "A badminton champion"
]

actions = [
    "announces retirement after",
    "breaks the world record for",
    "celebrates victory by",
    "challenges a rival to",
    "surprises fans with",
    "refuses to play after",
    "wins a competition for",
    "starts training for",
    "accidentally celebrates",
    "declares a new strategy for",
    "becomes famous for",
    "organizes a tournament for"
]


places = [
    "a cricket match on the Moon",
    "a football match in Mumbai",
    "the IPL final",
    "the Olympics",
    "a match against a team of robots",
    "a stadium full of dancing fans",
    "a badminton match at Red Fort",
    "a World Cup final",
    "a street cricket tournament",
    "a match in Bhopal",
    "a cricket match with 100 overs per team",
    "a secret training camp"
]


while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    user = input("which category you want fake news (sport)").strip().lower()
    if user == "sport":
        def sport(self):

            headline = f" BREAKING NEWS: {subject} {action} {place}"
            print("\n" + headline)
            user_input = input("\n do you want another headline(yes/no)").strip().lower()
            if user_input == "no":
                 break;

print("\n Thanks for using the Fake News Headline Genrator. Have a fun day")


