from agents import (
    writer_chain,
    critic_chain,
    build_reader_agent,
    build_search_agent
)


def run_research_pipeline(topic: str) -> dict:

    state = {"topic": topic}

    # STEP 1: Search Agent

    print("\n" + "=" * 50)
    print("STEP 1 - Searching the web")
    print("=" * 50)

    search_agent = build_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            ("user",
             f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_results"] = search_result["messages"][-1].content

    print(state["search_results"])


    # STEP 2: Reader Agent

    print("\n" + "=" * 50)
    print("STEP 2 - Extracting detailed website content")
    print("=" * 50)

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            ("user",
             f"Based on the following search results about '{topic}', "
             f"pick the most relevant URLs and scrape them for deeper content.\n\n"
             f"Search Results:\n{state['search_results']}")
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content

    print(state["scraped_content"])


    # Combine research information

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )


    # STEP 3: Writer

    print("\n" + "=" * 50)
    print("STEP 3 - Generating research report")
    print("=" * 50)

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\nFinal Report:\n")
    print(state["report"])


    # STEP 4: Critic

    print("\n" + "=" * 50)
    print("STEP 4 - Critic is reviewing the report")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    print("\nCritic Report:\n")
    print(state["feedback"])

    return state


if __name__ == "__main__":

    topic = input("\nEnter a research topic: ")

    result = run_research_pipeline(topic)