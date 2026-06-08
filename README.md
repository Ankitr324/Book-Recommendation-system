# 📚 Book Recommendation System

A machine learning-based Book Recommendation System built using **Python**, **Pandas**, **Scikit-learn**, and **Streamlit**. The application recommends books similar to a user's selected book using a similarity-based recommendation engine.

## 🚀 Features

* Recommend books based on user selection
* Interactive web interface built with Streamlit
* Displays book covers, titles, and authors
* Fast recommendations using precomputed similarity scores
* Simple and user-friendly design

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

## 📂 Project Structure


Book-Recommendation-System/
│
├── app.py                  # Streamlit application
├── books.pkl               # Books dataset
├── similarity.pkl          # Similarity matrix
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
 


## 📊 How It Works

1. User selects a book from the dropdown menu.
2. The selected book's index is retrieved.
3. Cosine similarity scores are calculated from the precomputed similarity matrix.
4. Top similar books are identified.
5. Recommended books along with their cover images and authors are displayed.

## ⚙️ Installation

### Clone the Repository


git clone https://github.com/Ankitr324/Book-Recommendation-system.git
cd book-recommendation-system


### Install Dependencies


pip install -r requirements.txt


### Run the Application


streamlit run app.py


## 📸 Application Preview

* Select a book from the dropdown.
* Click the **Recommend** button.
* View personalized book recommendations with cover images.

## 📈 Machine Learning Approach

The recommendation engine uses:

* Collaborative Filtering
* Cosine Similarity
* Feature Vector Representation

The similarity matrix is precomputed to ensure fast recommendation generation.

## 🔮 Future Enhancements

* Content-based recommendations
* Hybrid recommendation system
* User authentication
* Personalized recommendations
* Book search functionality
* Book ratings and reviews integration

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repository and submit a pull request.

## 📜 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Developed as a Machine Learning project to demonstrate recommendation systems and Streamlit deployment.
