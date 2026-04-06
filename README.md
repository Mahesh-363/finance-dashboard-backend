\---



\## Tech Stack



\- Python

\- Django

\- Django REST Framework

\- SQLite Database



\---



\## API Endpoints



\### Financial Records



GET Records





/api/finance/records/





Create Record





POST /api/finance/records/





\---



\### Dashboard Summary





GET /summary/





\---



\## Setup Instructions



Clone Repository





git clone <repo\_url>





Create Virtual Environment





python -m venv venv





Activate



Windows





venv\\Scripts\\activate





Install Dependencies





pip install -r requirements.txt





Run Migrations





python manage.py migrate





Create Superuser





python manage.py createsuperuser





Run Server





python manage.py runserver





\---



\## Sample Dashboard Output





{

"total\_income": 50000,

"total\_expense": 4000,

"net\_balance": 46000

}





\---



\## Optional Enhancements



\- Authentication Tokens

\- Pagination

\- Search Filtering

\- Soft Delete

\- Unit Tests



\---



\## Author



Mahesh

Backend Developer

