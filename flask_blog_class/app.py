import sqlite3
from flask import Flask, render_template, request, url_for, flash, redirect, abort

# make a Flask application object called app
app = Flask(__name__)

# set up app to reload upon changes - used in development only
app.config["DEBUG"] = True

app.config['SECRET_KEY'] = 'your secret key' # move to .config or .env file in production


# Function to open a connection to the database.db file
def get_db_connection():
    # create connection to the database
    conn = sqlite3.connect('database.db')
    
    # allows us to have name-based access to columns
    # the database connection will return rows we can access like regular Python dictionaries
    conn.row_factory = sqlite3.Row

    #return the connection object
    return conn


# use the app.route() decorator to create a Flask view function called index()
@app.route('/')
def index():

    # get a connection to the database
    conn = get_db_connection()

    # execute a query to read all posts from the posts table in the database
    posts  = conn.execute('SELECT * FROM posts').fetchall()
    
    # close the connection
    conn.close()

    # send the posts to the index.html template to be displayed
    return render_template('index.html', posts=posts)

# route to create a post
# GET request to display the page contents
# POST request to process the post data input
@app.route('/create/', methods=('GET', 'POST'))
def create():
    # determine if the page is being requested with a POST or GET request
    if request.method == 'POST':
        # get the title and content from user input
        title = request.form['title']
        content = request.form['content']
        
        # if title or content is not submitted, display an error message 
        # otherwise, make a database connection and insert the blog post content
        if not title:
            flash("Title is required.")
        elif not content:
            flash("Content is required.")
        else:
            conn = get_db_connection()
            # insert user input into the database
            conn.execute('INSERT INTO posts (title, content) VALUES (?, ?)', (title, content))
            # save changes and close connection
            conn.commit()
            conn.close()
            return redirect(url_for('index'))

    # display form to create a post
    return render_template('create.html')

app.run()