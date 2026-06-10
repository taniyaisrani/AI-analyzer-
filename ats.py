def calculate_ats_score(resume_text, jd_text):

    resume_words = set(
        resume_text.lower().split()
    )

    jd_words = set(
        jd_text.lower().split()
    )

    matched = resume_words.intersection(
        jd_words
    )

    score = (
        len(matched) /
        len(jd_words)
    ) * 100

    return round(score, 2)