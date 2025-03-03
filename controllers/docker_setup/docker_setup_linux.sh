#!/bin/bash
# Exit immediately if a command exits with a non-zero status
set -e
echo "Updating package index..."
sudo apt update -y
echo "Installing dependencies..."
sudo apt install -y apt-transport-https ca-certificates curl software-properties-common
echo "Adding Docker's official GPG key..."
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
echo "Adding Docker's repository..."
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
echo "Updating package index again..."
sudo apt update -y
echo "Installing Docker..."
sudo apt install -y docker-ce docker-ce-cli containerd.io
echo "Starting Docker service and enabling it to start on boot..."
sudo systemctl start docker
sudo systemctl enable docker
echo "Verifying Docker installation..."
docker --version
echo "Downloading Docker Compose binary..."
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
echo "Applying executable permissions to Docker Compose binary..."
sudo chmod +x /usr/local/bin/docker-compose
echo "Verifying Docker Compose installation..."
docker-compose --version
echo "Adding current user to Docker group..."
sudo usermod -aG docker $USER
echo "Installation complete. Please log out and log back in for the Docker group changes to take effect."









