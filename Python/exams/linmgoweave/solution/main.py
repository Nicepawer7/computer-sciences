import sys

WORDS_FILE = 'words.txt'
PATTERN_FILE = 'pattern.txt'


def read_file(): #return pattern,wordlist
    try:
        with open(WORDS_FILE) as words_file:
            words_list = words_file.read().strip().split('\n') #read, remove spaces in between, split every line
        with open(PATTERN_FILE) as pattern_file:
            pattern = pattern_file.read().strip()
    except OSError:
        print('OS error')   
        sys.exit()

    return pattern,words_list

def compute_score(occurance): #takes dict word: nOccurance return dict word:score
    scores = dict()
    total = 0
    for word in occurance:
        score = len(word) * occurance[word]
        if score not in scores.values() and score > 0:
            scores[word] = score
            total += score
    return scores, total

def main():
    pattern,words = read_file()
    occurance = dict()
    for word in words:
        occurance[word] = 0
        for i in range(len(pattern)):
            if word == pattern[i:(i +len(word))]:
                occurance[word] += 1
    print(occurance)
    score,total = compute_score(occurance=occurance)
    for word in score:
        print(f'{word}:{score[word]}')



if __name__ == '__main__':
    main()