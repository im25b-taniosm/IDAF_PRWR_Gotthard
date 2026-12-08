set -e
echo 'Installing dependencies...'
py -m pip install -r requirements.txt
echo 'Dependencies successfully installed.'
echo 'Setting up the database...'
py setup.py
echo 'Starting the Backend...'
py main.py