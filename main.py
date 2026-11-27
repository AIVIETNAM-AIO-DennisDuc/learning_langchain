from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama 


load_dotenv(override=True)

def main():
    print("Hello from langchain-course!")
    information = """
    Andrew Yan-Tak Ng (Chinese: 吳恩達; born April 18, 1976) is a British-American computer scientist and technology entrepreneur focusing on machine learning and artificial intelligence (AI). Ng was a cofounder and head of Google Brain and was the former Chief Scientist at Baidu.

    Ng is an adjunct professor at Stanford University (formerly associate professor and Director of its Stanford AI Lab or SAIL). Ng has also worked in online education, cofounding Coursera and DeepLearning.AI. He has spearheaded many efforts to "democratize deep learning" teaching over 8 million students through his online courses. Ng is renowned globally in computer science, recognized in Time magazine's 100 Most Influential People in 2012 and Fast Company's Most Creative People in 2014. His influence extends to being named in the Time100 AI Most Influential People in 2023.

    In 2018, he launched and currently heads the AI Fund, initially a $175-million investment fund for backing artificial intelligence startups. He has founded LandingAI [wd], which provides AI-powered SaaS products. On April 11, 2024, Amazon announced Ng's appointment to its board of directors.

    """

    summary_template = """
    given the information {information} about the person I want you to create:
    1. A short summary 
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    
    llm = ChatOpenAI(temperature=0, model="gpt-5")
    chain = summary_prompt_template | llm  

    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
