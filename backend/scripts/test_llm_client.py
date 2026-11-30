from backend.app.services.llm_client import llm_client


def main():
    response = llm_client.generate_response(
        system_prompt=(
            "You are ClauseIQ, an AI assistant specializing "
            "in commercial contract analysis."
        ),
        user_prompt=(
            "What are three important fields to extract "
            "from a vendor supply agreement? "
            "Answer briefly in bullet points."
        )
    )

    print("\nLLM RESPONSE:\n")
    print(response)


if __name__ == "__main__":
    main()