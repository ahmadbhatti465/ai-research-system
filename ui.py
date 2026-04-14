import streamlit as st
from pipeline import run_research_pipeline

st.set_page_config(page_title="AI Research Agent", layout="wide")

st.title("🤖 Multi-Agent AI Research System")
st.markdown("Enter a topic below, and our autonomous AI agents will search the web, read pages in-depth, draft a detailed report, and critique their own work!")

topic = st.text_input("What would you like to research today?", placeholder="e.g. Impact of AI on healthcare")

if st.button("Start Research"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner(f"Agents are researching: {topic}..."):
            try:
                # Run the pipeline
                result = run_research_pipeline(topic)
                
                st.success("Research Complete!")
                
                # Display the results
                tab1, tab2, tab3, tab4 = st.tabs(["Final Report", "Critic Feedback", "Search Results", "Raw Scraped Content"])
                
                with tab1:
                    st.header("Research Report")
                    st.markdown(result.get("report", "No report generated."))
                    
                with tab2:
                    st.header("Evaluation & Weaknesses")
                    st.markdown(result.get("feedback", "No feedback available."))
                    
                with tab3:
                    st.header("Search Intelligence")
                    st.text(result.get("search_result", "No search results."))
                    
                with tab4:
                    st.header("Deep Read Content")
                    # Scraped content can be huge, show in a text area
                    st.text_area("Content from the top source:", result.get("scrapped_content", "None"), height=400)
                    
            except Exception as e:
                st.error(f"An error occurred during research: {e}")
