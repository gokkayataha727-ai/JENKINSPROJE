#!/bin/bash
# Hatalarda durması için
set -e

echo "Sistem güncelleniyor..."
sudo apt-get update -y

echo "Python, Git ve Java kuruluyor..."
sudo apt-get install -y python3 python3-pip python3-venv git default-jre curl

echo "Jenkins anahtarı ve deposu ekleniyor..."
curl -fsSL https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key | sudo tee /usr/share/keyrings/jenkins-keyring.asc > /dev/null
echo deb [signed-by=/usr/share/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/ | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null

echo "Jenkins kuruluyor..."
sudo apt-get update -y
sudo apt-get install -y jenkins

echo "Jenkins servisi başlatılıyor..."
sudo systemctl enable --now jenkins

echo "Gerekli izinler ayarlanıyor (Jenkins kullanıcısına sudo yetkisi vs.)..."
# Jenkins'in komutları şifresiz çalıştırabilmesi için sudoers dosyasına ekleyelim
echo "jenkins ALL=(ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/jenkins

echo "---------------------------------------------------------"
echo "Kurulum Tamamlandı!"
echo "Jenkins'in varsayılan şifresi:"
sudo cat /var/lib/jenkins/secrets/initialAdminPassword
echo "---------------------------------------------------------"
echo "Tarayıcınızdan http://192.168.1.80:8080 adresine giderek Jenkins kurulumunu tamamlayabilirsiniz."
