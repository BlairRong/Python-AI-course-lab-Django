2026.1.7 Todays Lab: Django

Download Miniconda from here:
https://repo.anaconda.com/miniconda/

Im using version 4.12
Install it and open up CMD or Anaconda Prompt and type this in the terminal to create an enviroment:

Conda create --name MyDjangoEnv python=3.6

When that is installed you can activate the env for example:
activate MyDjangoEnv

And the rest is exactly like i did in the lecture (See recording if you missed it)

Lab:
Create a new django project and call it: Project_two
Create a new Django App: ”AppTwo”
Create an Index View that returns: <em> My Second App </em>
Link this view to the urls.py file



2026.1.8 Todays lab: Templates
 
You will create one page: index.html
Step A — View
In views.py, send a dictionary to the template with:
A welcome message (string)
Your course name (string)
A number (example: “students_today”)
Your name (string)
Step B — Template variables
In index.html, display all values from the view using:
{{ variable_name }}
Your page must show:
A heading that uses the welcome message
A paragraph showing course name and your name
A paragraph showing the number value
Step C — Static files
In the same template:
Load static: {% load staticfiles %}
Link to your CSS file using {% static %}
Show one image using {% static %}
CSS requirement
In your CSS file:
Change the background color
Change the heading style (color + font size)
Add a border around the image
 
Optional Lab (HTML and CSS)
 
Create a single webpage with:
A big heading at the top (your name or “Student Profile”)
A short paragraph under it (2–3 sentences)
A “Hobbies” section with an unordered list (3 items)
A footer line at the bottom (e.g., “Made by …”)
CSS requirements
Create a separate mystyle.css file and style:
The body background color
The font for the whole page
The heading color and size
Add a border + padding to the “Hobbies” section
Center the main heading
https://www.w3schools.com/html/default.asp
https://www.w3schools.com/css/default.asp
Well organized and easy to understand Web building tutorials with lots of examples of how to use HTML, CSS, JavaScript, SQL, Python, PHP, Bootstrap, Java, XML and more.




2026.1.9 lab: Admin
The natural step after we have created a database using Django and some fake data in the lecture, is to show our fake data in a webpage like this:
 
 
Create a model  just like i did in the lecture.
install faker [pip install faker].
Generate fake data with your script.
Present it (see picture above) to the user in a webpage.