from openai import AzureOpenAI, AsyncAzureOpenAI, Runner
from agents import Agent, OpenAIProvider
from azure.identity import DefaultAzureCredential, get_bearer_token_provider, AzureADTokenProvider, ClientSecretCredential


api_version = "2023-07-01-preview"
api_endpoint = "https://my-resource.openai.azure.com"
chat_model_name = "gpt-4o-mini"
resposne_model_name = "gpt-5-nano"
subscription_key= ""
scopes = "https://cognitiveservices.azure.com/.default"


def sync_main() -> None:

    azure_cred = ClientSecretCredential(
        tenant_id= "", # Should be a Microsoft Entra tenant's id (also called its 'directory id')
        client_id= "", # Client_id should be the id of a Microsoft Entra application
        client_secret= "" # Secret should be a Microsoft Entra application's client secret
    )
    

    token_provider: AzureADTokenProvider = get_bearer_token_provider(azure_cred, scopes)

    client = AzureOpenAI(
        api_version=api_version,
        azure_endpoint=api_endpoint,
        azure_ad_token_provider=token_provider,
        azure_deployment=chat_model_name,
        default_headers={
            "sub_key": subscription_key
        }
    )

    completion = client.chat.completions.create(
        model=chat_model_name,
        messages=[
            {
                "role": "user",
                "content": "Hi",
            }
        ],
    )

    print(completion.to_json())

    async_chat_client = AsyncAzureOpenAI(
        api_version=api_version,
        azure_endpoint=api_endpoint,
        azure_ad_token_provider=token_provider,
        azure_deployment=chat_model_name,
        default_headers={
            "sub_key": subscription_key
        }
    )

    chat_completetions_model_provider = OpenAIProvider(
        openai_client=async_chat_client,
        use_responses=False
    )  

    chat_completions_agent = Agent(
        name="English agent",
        instructions="You only speak English",
        model=chat_completetions_model_provider.get_model(chat_model_name),
    )

    result = Runner.run_sync(chat_completions_agent, "How are you?")
    print(result.final_output)  

    async_responses_client = AsyncAzureOpenAI(
        api_version=api_version,
        azure_endpoint=api_endpoint,
        azure_ad_token_provider=token_provider,
        azure_deployment=resposne_model_name,
        default_headers={
            "sub_key": subscription_key
        }
    )

    responses_model_provider = OpenAIProvider(
        openai_client=async_responses_client,
        use_responses=True
    )  

    responses_agent = Agent(
        name="English agent",
        instructions="You only speak English",
        model=responses_model_provider.get_model(resposne_model_name),
    )

    result = Runner.run_sync(responses_agent, "How are you?")
    print(result.final_output)  