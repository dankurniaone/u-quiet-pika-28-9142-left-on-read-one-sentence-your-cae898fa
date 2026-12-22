import os

# Tournament, scored specificity/surprise/freshness out of 5:
# shower reply rinsed away 4/4/4; phone died, chat became archaeology 4/4/4;
# 3:12 a.m. dream reply 5/5/4; waiting for a worthy reply 3/3/3;
# unsent 'haha yes' draft guarded six days 4/4/4; cat chose silence 4/3/2;
# nodded through the screen in a meeting 4/4/4; open message became furniture 5/4/5;
# three drafts held an election 3/4/4; screen-time report alibi 5/5/5;
# one episode became the whole cast 4/4/3; silence of an expensive lawyer 4/5/5;
# red-light rehearsal parked with the car 5/4/5.
# Winner: the screen-time report, because the phone itself supplies the evidence.
LINE = (
    "My screen-time report says I found four hours for my phone yesterday, "
    "so I'm honestly as shocked as you that not one of those minutes went on typing back."
)

def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass

if __name__ == "__main__":
    main()
