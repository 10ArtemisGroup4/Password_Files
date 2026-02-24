RESET = '\033[0m'
class color:
    GREEN = '\033[32m'
    RED = '\033[31m'
import sys
import time
def text (t) :
    for char in t:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.1)
greeting = "Hello, "
name = input("What's your name?:")
text(greeting + name + "!")
print("\n")
text("Do you wish to know Triztan's Resume?")
option = input(color.GREEN + "(Type Yes):" + RESET)
print("\n")
if (option == "Yes"):
    text("Canlas, Triztan V.")
    text("\nMGR Subd. Malabanban Norte, Candelaria, Quezon \n09055225400\ntriztancanlas1607@gmail.com")
    print("\n")
    text("Personal Background				Age: 18\n								Birthday: January 10, 2007\n								Address:MGR Subd. Malabanban Norte, Candelaria, Quezon")
    print("\n")
    text("Objectives					I am a motivated and dedicated student seeking to gain practical experience in a dynamic and growth-oriented environment. My goal is to\n								apply academic knowledge to real-world challenges while developing professional skills. I am eager to contribute positively to team efforts \n								and learn from experienced professionals. With strong communication and problem-solving abilities, I aim to support organizational goals effectively. ")
    text("\n								I am looking for an opportunity that fosters both personal and career growth.")
    print("\n")
    text("Education					Polytechnic University of the Philipines-Sta. Mesa, Main\n								Bachelor of Science in Computer Engineering\n								2025-Present")
    text("\n         					Manuel S. Enverga University Foundation-Candelaria, Inc.\n								Senior High School\n								Attended 2023-2025")
    text("\n         					Tayabas Western Academy\n								Junior High School\n								Attended 2019-2023")
    text("\n         					Malabanban Norte Elementary School\n								Elementary Education\n								Attended 2013-2019")
    print("\n")
    text("Relevant Experiences /Skills					SPG Treasurer of Malabanban Norte Elementary School (2018-2019)\n								SPG District Leadership Training Participant (2019)\n								Yes-O Public Information Officer (2016-2018)")
    text("\n         					MNES-DLC Head Lyrist (2018-2019)\n								TWA Campaign Manager/Representative (2021 – 2022)\n								Rotaract Club of Candelaria: 𝙍𝙀𝘿 𝙇𝙄𝙂𝙃𝙏, 𝙂𝙍𝙀𝙀𝙉 𝙇𝙄𝙂𝙃𝙏 𝙉𝙊 𝙈𝙊𝙍𝙀: ")
    text("\n         					𝙑𝙄𝙊𝙇𝙀𝙉𝘾𝙀 𝘼𝙉𝘿 𝘽𝙐𝙇𝙇𝙔𝙄𝙉𝙂, 𝙒𝙀 𝘼𝘽𝙃𝙊𝙍. TWA Delegate (2021-2022)\n								UPEIQ Quiz Bee Participant (Science Department-Head) (2022-2023)\n								Head Lyrist of the TWA-DLC (2022-2023)")
    text("\n         					Head of the Sports-fest Yell (TWA) (2022-2023)\n								Silver National Qualifier-PDLAI Qualifying for Nationals (MSEUFCI-DLC) (2023-2024)\n								Member of Math Society SIGMA (Group Leader) (2023-2024)")
    text("\n         					SSG Grade 12 Representative (2024-2025)\n								EUC-Sanlingan Social Science Department Head (2024-2025)\n								Committee Head of the Battle of the Bands (Valentine’s Event) (2024-2025)")
    text("\n         					MSEUF-CI Leadership Awardee (2024-2025)")
    print("\n")
    text("Achievements/Awards					Most Cooperative Awardee (TWA)\n								Best in MAPEH (TWA)\n								Best in TLE (TWA)\n								Overall Rank 3 of Batch 2022 - 2023 (TWA)")
    text("\n         					Consistent With High Honors (1st - 3rd Quarter-MSEUF-CI) \n								With Highest Honor (Gr 11-4th Quarter)\n								Rank 2 of Grade 11 STEM (MSEUF-CI)")
    text("\n         					Overall Rank 3 of Grade 11 (MSEUF-CI) \n								Best in Oral Communication, (2023-2024)\n								Consistent With High Honors (1st - 3rd Quarter-EUC)\n								With Highest Honor (Gr 12-4th Quarter)")
    text("\n         					Best in Capstone \n								Best in Research Project\n         					Special Contribution as Member of Drum and Lyre Ensemble\n								Special Contribution as Member of EUC Sanlingan ")
    text("\n         					Meritorious Service Awardee in Quezon Music Championship\n								Meritorious Service Awardee in Academic\n								Leadership Awardee\n								Overall Rank 3 of Grade 12 STEM (EUC)\n								Meritorious Service Awardee in Cheerdance")
    print("\n")
    text("Reference/s					Gemar E. Santos\n								MSEUF-CI SHS Faculty Member\n								gemarsantos109@gmail.com\n								09953330219")

