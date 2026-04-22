import os
import re
from collections import Counter
import matplotlib.pyplot as plt

class TextOperation:
    def __init__(self):
        self.collect = []
        self.Textfile=""

    def pro(self, AllWords, common):
        noStopWord = ""

        for word in AllWords:
            if word not in common:
                noStopWord += word + " "
        self.collect = noStopWord.split()

    def sort(self,fileName):
        totalWord = Counter(self.collect)
        print(f"Total number of words without stop words: {len(totalWord)}\n")

        self.collect = sorted(totalWord.items(), key=lambda x: x[1],reverse=True)

        print("Sorted by Frequency:")
        i=1
        for word, freq in self.collect:
            print(f"{i} | Rank*freq ={i*freq}  : {word} : {freq}")
            i=i+1

        ranks = list(range(1, len(self.collect) + 1))
        frequencies = [freq for word, freq in self.collect]

        plt.figure(figsize=(8, 5))
        plt.scatter(ranks, frequencies, alpha=0.4, label="Data Points")  # Dots
        plt.plot(ranks, frequencies, color='blue', linestyle='-', label="Connecting Line")  # Connecting line
        plt.title("Frequency vs. Rank for file : "+fileName)
        plt.xlabel("Rank")
        plt.ylabel("Frequency")
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def luhns(self):
        lower_cutoff = 3
        upper_cutoff = int(len(self.collect) * 0.05)

        print("\nBased on luhn's idea the following are words for indexing : \n")
        i=1
        for word, freq in self.collect[upper_cutoff:]:
            if freq >= lower_cutoff:
                print(f"{i} : {word} : {freq}")
                i=i+1
        
class Data:
    def __init__(self):
        self.text = ""
    def lower_remove(self, text):
        self.text = text.lower()
        return ''.join(char if char.isalpha() or char.isspace() else "" for char in self.text)

if __name__ == "__main__":
    pr = Data()
    tx = TextOperation()
    pr.Textfile = "C://Users//OWNER//Desktop//ISR Assignment 1//doc.txt"

    if os.path.exists(pr.Textfile):
        with open(pr.Textfile, 'r', encoding='utf-8') as document:
            pr.text = " ".join(document.readlines())
    else:
        print("The file can't be found!")

    removeTags = re.sub(r'<[^>]+>', '', pr.text)
    cleanText = ' '.join(removeTags.split())

    stopwords = [
        "a", "an", "and", "are", "as", "at", "be", "but", "by",
        "for", "if", "in", "into", "is", "it", "no", "not", "of", "on",
        "or", "such", "that", "the", "their", "then", "there", "these",
        "they", "this", "to", "was", "will", "with", "he", "she", "we",
        "you", "i", "me", "my", "mine", "our", "your", "his", "her", "its",
        "from", "have", "has", "had", "do", "does", "did", "so", "too",
        "very", "can", "just", "also", "only", "been", "being", "were",
        "am", "what", "which", "who", "whom", "where", "when", "why",
        "how", "all", "any", "some", "no", "nor", "both", "each", "few",
        "more", "most", "other", "same", "than", "too", "very", "s", "t",
        "don", "now", "over", "under", "again", "once"
    ]

    tx.pro(pr.lower_remove(cleanText).split(), stopwords)
    tx.sort(pr.Textfile)
    tx.luhns()