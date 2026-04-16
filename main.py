from app import app   # import the Flask app object from app.py

def run():
    """
    Start the web application.
    This function will be called by the marker to run the project.
    """
    app.run(debug=True)   # change debug to False later for the final version


if __name__ == "__main__":
    run()
    