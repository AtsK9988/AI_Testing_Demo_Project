pipeline {
    agent any

    options {
        timestamps()
    }

    triggers {
        // Check GitHub for new commits every ~5 minutes
        pollSCM('H/5 * * * *')
    }

    environment {
        // Keep the browser inside the workspace so it works when Jenkins runs as a service
        PLAYWRIGHT_BROWSERS_PATH = "${WORKSPACE}\\pw-browsers"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                bat 'python -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
                bat '.venv\\Scripts\\python.exe -m playwright install chromium'
            }
        }

        stage('Test') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest -v --junitxml=reports\\junit.xml'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
        }
    }
}
