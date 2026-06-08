import streamlit as st
import pickle
import joblib


st.markdown("""
<h1 style='text-align:center; color:#FF4B4B;'> 📚 Book Recommendation System</h1>
<p style='text-align:center;'>Discover your next favorite book!</p>""", unsafe_allow_html=True
)


with open("books.pickle", 'rb') as b:
    books=pickle.load(b)

book=books['Book-Title'].values

similarity=joblib.load("similarity.joblib")



def recommend(book_name, top_n=5):
    book_index=books[books['Book-Title']==book_name].index[0]
    recommendations=similarity[book_index]

    book_list=sorted(enumerate(recommendations), reverse=True, key=lambda x:x[1])[1:top_n+1]

    recommended_books=[]
    for i in book_list:
        recommended_books.append(books.iloc[[i[0]]]['Book-Title'].values[0])

    return recommended_books



book_name=st.selectbox("Enter the book name", book)

if st.button("Recommend"):
    
    r=recommend(book_name)

    st.subheader("📚 Recommended Books")

    for i in r:
        st.write(i)