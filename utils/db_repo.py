from utils.database import social_network_database


def get_social_network_database():
    return [
        {
            "id": "+233536887642",
            "name": "Doughlas Fiifi",
            "struggles": ["depression", "suicidal ideation", "grief"],
            "story": "Lost my dad in final year. Stopped eating, I couln't believe it, it was a hard experience for me, stopped going to class. Spent three weeks thinking everyone would be fine without me. But amidst the chaos, I found light, I am willing to be an encouragement to anyone who needs it.",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Isabella Nketia",
            "struggles": ["toxic relationship", "emotional abuse"],
            "story": "he would tell me I was nothing, then apologize, then do it again. I kept thinking I was the problem. Took me eight months to leave. The hardest part wasn't leaving — it was unlearning what he made me believe about myself. But thanks to God I am bettwe now, I run a company, get up early for gym every morning, I am at the best part of my life now",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Frederick Newton",
            "struggles": ["academic pressure", "burnout"],
            "story": "Failed my biochem paper twice. Krebs cycle, enzyme kinetics, all of it just wouldn't stick. I was studying 14 hours a day and getting worse. Turned out I was too exhausted to retain anything. I started takings slowly, attending, classes, reviewing exam and quiz papers. I eventually passed with an A+. I believe I can be of help to others.",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Nii Ayitey Qyaue",
            "struggles": ["suicidal ideation", "isolation"],
            "story": "There was a night I had it planned out. I didn't go through with it because I texted a friend at 2am and he picked up. I'm not going to dress it up — it was that close. I'm here. I talk about it now because silence is what almost killed me.",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Akosua Boateng",
            "struggles": ["depression", "grief"],
            "story": "My mum died and I functioned for six months like nothing happened. Then I crashed completely. Couldn't get out of bed, failed two courses. Grief doesn't wait for you to be ready. I learned that the hard way and came out the other side.",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Petra Sam",
            "struggles": ["toxic relationship", "abuse", "low self-worth"],
            "story": "My boyfriend isolated me from my friends slowly, so slowly I didn't notice until I had no one. When I finally left I had to rebuild everything — friendships, confidence, the way I talked to myself. It took a year but I got there.",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Babalawo Tobi",
            "struggles": ["academic pressure", "krebs cycle", "exam anxiety"],
            "story": "I genuinely cried over cellular respiration for two weeks. It felt like everyone else understood it instinctively and my brain just refused. What finally worked was drawing the whole cycle by hand every morning until it was automatic. Passed with a B.",  # noqa
        },
        {
            "id": "+233536887642",
            "name": "Pius Nii Quaye",
            "struggles": ["anxiety", "depression", "loneliness"],
            "story": "First year away from home. Knew nobody, couldn't sleep, convinced myself I had made the wrong decision coming here. The loneliness felt physical. Joined one club on a whim, met one person, and slowly it changed. It really does just take one.",  # noqa
        },
    ]


def add_user(id: str, name: str, struggles: list[str], story: str):
    social_network_database["users"].append(
        {"id": id, "name": name, "struggles": struggles, "story": story}
    )
