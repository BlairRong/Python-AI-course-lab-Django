2026.1.12 Todays Lab: Forms
 
 
Start by creating a new django project/app
Create forms.py and a template folder
Create a form class called SupportTicketForm with these fields:
Full name
Email
Textarea
Optional: Category(dropdown menu)
     "Login problem"
      "Payment"
      "Bug report"
       "Other"

Validation requirments:
Message must be at least 20 characters.
Full name must contain at least 2 words (first + last name).
 
Create a view(e.g ticket_view)
Create a template for the form page that displays the form. Shows validation errors on the page if submission is invalid
 
 Testing checklist:
Submit an empty form → should show errors
Submit an invalid email → should show errors
Message shorter than 20 chars → should show errors
Full name with only one word → should show errors

No need to save the data in a database for now. Just do a print in the console just like we did in the lecture.