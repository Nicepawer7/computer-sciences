FILE_NAME = 'strawberry.txt'
from string import punctuation
def read_file(file_name):
    try: 
        with open(file_name) as file:
            text = file.read().splitlines()
            for i,line in enumerate(text):
                text[i] = line.strip(punctuation).lower()
            return text #list of line without . or ,
                
    except OSError:
        pass


def main():
    song = read_file(FILE_NAME)
    result = list()
    for line in song:
        line_list = line.split()
        for i in range(len(line_list)-1):
            if (len(line_list[i]) == len(line_list[i+1])) and (len(line_list[i]) == len(line_list[i + 2])):
                result.append((line_list[i].upper(),line_list[i+1].upper(),line_list[i+2].upper()))
    print(result)
                

                    



if __name__ == '__main__':
    main()