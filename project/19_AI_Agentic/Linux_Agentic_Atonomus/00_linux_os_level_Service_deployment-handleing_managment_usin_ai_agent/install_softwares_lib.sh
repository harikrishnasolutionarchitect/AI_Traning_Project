pip install crewai streamlit python-dotenv
pip freeze > requirements.txt


#Step 5: Prepare for Linux service deployment
#1.Create a virtual environmen
# sh
# python3 -m venv venv
# source venv/bin/activate

#2.Install dependencies
# sh
#pip install crewai streamlit python-dotenv
#pip freeze > requirements.txt


#Step 6: Deploy as a systemd service on Linux
# Systemd is a service manager used by most modern Linux distributions (like Ubuntu, Debian, and Fedora). 
# 1.Create the project directory on your Linux server.
# sh
# # Log in to your server via SSH
# mkdir ~/multi_agent_app
# cd ~/multi_agent_app

# 2.Transfer your files.
# Copy the app.py, crew.py, .env, and requirements.txt files to this new directory on your server. You can use scp or git.
# 3.Create the service file.
# This file tells systemd how to run and manage your application.
# sudo nano /etc/systemd/system/multi_agent_app.service
# Add the following content to the file:
# [Unit]
# Description=Multi-Agent Blog Post Generator
# After=network.target
# [Service]
# User=your_username
# WorkingDirectory=/home/your_username/multi_agent_app
# ExecStart=/home/your_username/multi_agent_app/venv/bin/python /home/your_username/multi_agent_app/app.py
# Restart=always
# [Install]
# WantedBy=multi-user.target
# 4.Enable and start the service.
# sudo systemctl enable multi_agent_app.service
# sudo systemctl start multi_agent_app.service  
# 5.Check the service status.
# sudo systemctl status multi_agent_app.service
# 6.View logs.
# journalctl -u multi_agent_app.service -f
#Step 7: Access the application
# Open your web browser and navigate to http://your_server_ip:8501 to access the Streamlit application.

