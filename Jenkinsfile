pipeline {
    agent any

    stages {
        stage('Repoyu Klonla / Guncelle') {
            steps {
                // GitHub'dan kodu çek
                git url: 'https://github.com/gokkayataha727-ai/JENKINSPROJE.git', branch: 'main'
            }
        }

        stage('Ortam Hazirla') {
            steps {
                sh '''
                    # Sanal ortam yoksa oluştur
                    if [ ! -d "venv" ]; then
                        python3 -m venv venv
                    fi
                    # Bağımlılıkları yükle
                    ./venv/bin/pip install --quiet -r requirements.txt
                '''
            }
        }

        stage('Testleri Calistir') {
            steps {
                sh '''
                    ./venv/bin/pytest test_app.py -v
                '''
            }
        }

        stage('Servisi Yeniden Baslat') {
            steps {
                sh '''
                    # Eğer eski bir süreç çalışıyorsa durdur
                    pkill -f "python3 app.py" || true
                    sleep 1
                    # Servisi arka planda başlat
                    nohup ./venv/bin/python3 app.py > app.log 2>&1 &
                    echo "Servis baslatildi!"
                    sleep 2
                    # Servis çalışıyor mu kontrol et
                    curl -s http://localhost:5000/ | grep "Hosgeldiniz" && echo "API ayakta!" || echo "API kontrol edilemedi"
                '''
            }
        }
    }

    post {
        success {
            echo '✅ CI/CD Pipeline basariyla tamamlandi! Yeni kod canlida.'
        }
        failure {
            echo '❌ Pipeline basarisiz oldu. Lutfen loglari inceleyin.'
        }
    }
}
