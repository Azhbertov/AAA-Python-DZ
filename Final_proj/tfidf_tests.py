from tfidf import KeywordExtractor, TfidfVectorizer


def test_tfidf():
    texts = ['science physics', 'science chemistry']
    extractor = KeywordExtractor(TfidfVectorizer(), top_n=2)
    extractor.fit(texts)
    first, second = extractor.extract(texts)

    assert [word for word, weight in first] == ['physics', 'science']
    assert [word for word, weight in second] == ['chemistry', 'science']
    assert first[0][1] > first[1][1] == 0.5


if __name__ == '__main__':
    test_tfidf()
