#!/bin/bash
sudo apt update
sudo apt install -y python3-pip git
cd /home/ubuntu/app
pip3 install -r requirements.txt
nohup python3 app.py > output.log 2>&1 &
