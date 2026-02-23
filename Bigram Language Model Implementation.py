from collections import defaultdict

corpus = [
    "<s> I love NLP </s>",
    "<s> I love deep learning </s>",
    "<s> deep learning is fun </s>"
]

sentences = [sentence.split() for sentence in corpus]

unigram_counts = defaultdict(int)
bigram_counts = defaultdict(int)

for sentence in sentences:
    for i in range(len(sentence)):
        unigram_counts[sentence[i]] += 1
        if i < len(sentence) - 1:
            bigram = (sentence[i], sentence[i+1])
            bigram_counts[bigram] += 1

def bigram_prob(w1, w2):
    return bigram_counts[(w1, w2)] / unigram_counts[w1]

def sentence_probability(sentence):
    words = sentence.split()
    prob = 1.0
    for i in range(len(words) - 1):
        prob *= bigram_prob(words[i], words[i+1])
    return prob

s1 = "<s> I love NLP </s>"
s2 = "<s> I love deep learning </s>"

p1 = sentence_probability(s1)
p2 = sentence_probability(s2)

print("Unigram Counts:", dict(unigram_counts))
print("Bigram Counts:", dict(bigram_counts))

print("\nP(S1) =", p1)
print("P(S2) =", p2)

if p1 > p2:
    print("\nModel prefers S1 because it has higher probability.")
else:
    print("\nModel prefers S2 because it has higher probability.")