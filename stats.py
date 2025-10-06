import os
import sys
import config # pyright: ignore[reportMissingImports]

filepath = config.file_path


def get_book_text(filepath):
    with open(config.file_path) as f:
        #f is a file object
        file_contents = f.read()
    return file_contents


def get_num_words():
    file_contents = get_book_text(filepath)
    file_contents_split = file_contents.split()
    num_words = len(file_contents_split)
    #print(f'Found {num_words} total words')
    return num_words


def get_num_characters():
    character_dic = {}
    isalpha_dic = {}
    file_contents = get_book_text(filepath)
    characters = file_contents.lower()
    for char in characters:
        if char.isalpha() == False and char in isalpha_dic:
            isalpha_dic[char] += 1
        elif char.isalpha() == False and char not in isalpha_dic:
            isalpha_dic[char] = 1
        elif char in character_dic:
            character_dic[char] += 1
        else:
            character_dic[char] = 1
    return character_dic


def print_char_dic():
    getCharacters = get_num_characters()
    sorted_getCharacters_by_value = sorted(getCharacters.items(), key=lambda item: item[1], reverse=True)
    reversed_sorted_getCharacters_by_value = dict(sorted_getCharacters_by_value)
    """for key, value in reversed_sorted_getCharacters_by_value.items():
        print(f'{key}: {value}')"""
    return reversed_sorted_getCharacters_by_value


def get_bookbot_report():
    reportHead = '=' * 12 + ' BOOKBOT ' + '=' * 12
    reportWordCount = '-' * 11 + ' Word Count ' + '-' * 11
    reportcharacterCount = '-' * 9 + ' Character Count ' + '-' * 9
    reportEnd = '=' * 12 + ' END ' + '=' * 12
    print(f'{reportHead}\nAnalyzing book found at {config.file_path}')
    getNum = get_num_words()
    print(f'{reportWordCount}\nFound {getNum} total words')
    printCharDic = print_char_dic()
    print(f'{reportcharacterCount}')
    for key, value in printCharDic.items():
        print(f'{key}: {value}')
    print(f'{reportEnd}')
