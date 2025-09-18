from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import VLLMOpenAI

def main():
    load_dotenv()  # Load environment variables from a .env file if present
    information = """
    Elon Reeve Musk (born 28 June 1971 in Pretoria, South Africa) is a South 
    African-Canadian-American entrepreneur and billionaire. He became known as the founder 
    and technical director of PayPal's predecessor X.com and the space company SpaceX, 
    as well as the head and co-owner of the electric car manufacturer Tesla. In addition, 
    he founded other companies and has held a majority stake in the microblogging service 
    X (formerly Twitter) since 2022.
    """
    summary_template = """
    given the information {information} about a person I want to create:
    1. A short summary
    2. two interesting facts about them
    """
    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatOpenAI(model="gpt-4.1", temperature=0)
    # this is the langchain which uses the langchain expression language to chain 
    chain = summary_prompt_template | llm
    response = chain.invoke({"information": information})


    print("response:", response.content)
    


if __name__ == "__main__":
    main()
