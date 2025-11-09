with open("mixed_stories.txt", 'r') as f:
    lines = f.readlines()
    for x,v in enumerate(lines):
        if x % 2 == 0:
            with open("story_A.txt", 'a') as A:
                A.write(v)
        else:
            with open("story_b.txt", 'a') as B:
                B.write(v)