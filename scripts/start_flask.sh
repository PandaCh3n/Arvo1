# #!/bin/bash
# sudo apt update
# sudo apt install -y python3-pip git
# cd /home/ubuntu/hello_world/app
# pip3 install -r requirements.txt
# nohup python3 app.py --host=0.0.0.0 --port=80 > out.log 2>&1 &


# #!/bin/bash
# sudo apt update
# sudo apt install -y python3-pip git socat

# cd /home/ubuntu/hello_world/app
# pip3 install -r requirements.txt

# nohup python3 app.py --host=0.0.0.0 --port=5000 > out.log 2>&1 &

# sleep 10

# sudo nohup socat TCP-LISTEN:80,reuseaddr,fork TCP:127.0.0.1:5000 > socat.log 2>&1 &



# #!/bin/bash
# set -e

# sudo apt update
# sudo apt install -y python3-pip git socat curl

# cd /home/ubuntu/hello_world/app
# pip3 install -r requirements.txt

# # 自动获取本机公网 IP 并替换 index.html 中的 localhost
# PUBLIC_IP=$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)
# sed -i "s|http://localhost:5000|http://$PUBLIC_IP|g" static/index.html

# # 启动 Flask 后端
# nohup python3 app.py --host=0.0.0.0 --port=5000 > out.log 2>&1 &

# # 使用 socat 转发 80 -> 5000
# sudo nohup socat TCP-LISTEN:80,reuseaddr,fork TCP:127.0.0.1:5000 > socat.log 2>&1 &

#!/bin/bash
sudo apt update
sudo apt install -y python3-pip git socat

cd /home/ubuntu/hello_world/app
pip3 install -r requirements.txt

# 替换 localhost 请求为相对路径
sed -i 's|http://localhost:5000||g' /home/ubuntu/hello_world/app/templates/index.html

nohup python3 app.py --host=0.0.0.0 --port=5000 > out.log 2>&1 &
# nohup python3 app.py > out.log 2>&1 &
# sudo nohup socat TCP-LISTEN:80,reuseaddr,fork TCP:127.0.0.1:5000 > socat.log 2>&1 &
sudo nohup socat TCP-LISTEN:80,reuseaddr,fork TCP:127.0.0.1:5000 > socat.log 2>&1 &





# #!/bin/bash
# cd /home/ubuntu/hello_world/app
# pip3 install -r requirements.txt
# sed -i 's|http://localhost:5000||g' templates/index.html
# nohup python3 app.py --host=0.0.0.0 --port=5000 > out.log 2>&1 &
# sudo nohup socat TCP-LISTEN:80,reuseaddr,fork TCP:127.0.0.1:5000 > socat.log 2>&1 &





