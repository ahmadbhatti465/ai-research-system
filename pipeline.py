from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic: str)->dict:
    state = {}
    print("\n ="*5)
    print("step 01- search agent is working")
    print("\n ="*5)
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user",f"find reliable sources for this topic: {topic}")]
    })
    state["search_result"] = search_result['messages'][-1].content

    print("\n state_results", state['search_result'])

    print("\n ="*5)
    print("step 02- reader agent is working")
    print("\n ="*5)
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",

        f"based on the following  search result  about '{topic}',"
        f"pick the relevent most url  and scrape it for  deeper content.\n\n"
        f"Search result: \n {state['search_result'][:800]}"

        )]
    })
    state["scrapped_content"] = reader_result['messages'][-1].content

    print("scrapped content:\n", state["scrapped_content"])


    print("\n ="*5)
    print("step 03- writing is drafting the report")
    print("\n ="*5)

    research_combined = (
        f"SEarch result : \n {state['search_result']}\n\n"
        f"detailed scrapped content : \n {state['scrapped_content']}\n\n"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n final report \n", state['report'])

    print("\n ="*5)
    print("step 04- critic is reviewing the report")
    print("\n ="*5)

    state["feedback"] = critic_chain.invoke({
        "report": state['report']
    })

    print("\n critic feedback\n", state['feedback'])

    return state


if __name__ == "__main__":
    topic = input("Enter the topic you want to research: ")
    result = run_research_pipeline(topic)
    print(result)   