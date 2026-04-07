import streamlit as st
import numpy as np
import pickle

with open('models/final_df.pkl', 'rb') as f:
    final_df = pickle.load(f)
with open('models/similarity_topk.pkl', 'rb') as f:
    similarity_data = pickle.load(f)

selected_book_id = st.session_state.get("selected_book_id")

if not selected_book_id:
    st.write("No book selected for recommendations.")
else:
    # Get index of selected book in final_df
    book_idx = int(final_df[final_df['bookId'] == selected_book_id].index[0])

    # NEW LOGIC
    book_indices = similarity_data["indices"][book_idx]
    book_scores = similarity_data["scores"][book_idx]

    # Sort scores descending
    sorted_idx = np.argsort(book_scores)[::-1]

    # Remove itself if present
    filtered = [i for i in book_indices[sorted_idx] if i != book_idx]

    # Get top 9 similar books excluding itself
    top_indices = filtered[:9]
    recommended_books = final_df.iloc[top_indices]

    st.title("Recommended Books")

    # Show 3x3 grid of recommended books
    for i in range(0, len(recommended_books), 3):
        cols = st.columns(3)
        for col, (_, book) in zip(cols, recommended_books.iloc[i:i+3].iterrows()):
            with col:
                st.image(book["coverImg"], width=120)
                st.markdown(f"*{book['title']}* by *{book['author']}*")
                if 'genres' in book and isinstance(book['genres'], str):
                    st.write(book['genres'][:1000] + "...")
                if st.button("Open Description", key=f"desc_right_{book['bookId']}"):
                    st.session_state['selected_book_id'] = book['bookId']
                    st.switch_page("pages/3_BookDet.py")
                st.divider()
