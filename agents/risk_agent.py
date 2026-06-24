from config import model

def risk_agent(review):

    prompt = f"""
    Analuze deployment risk

    Project:
    {project_description}
    """

    response = model.generate_content(prompt)

    return response.text