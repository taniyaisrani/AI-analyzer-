def generate_recommendations(skills):

    recommendations = []

    if "python" not in skills:
        recommendations.append(
            "Learn Python"
        )

    if "sql" not in skills:
        recommendations.append(
            "Learn SQL"
        )

    if "machine learning" not in skills:
        recommendations.append(
            "Learn Machine Learning"
        )

    if "aws" not in skills:
        recommendations.append(
            "Learn Cloud Computing (AWS)"
        )

    return recommendations