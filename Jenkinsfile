pipeline {
    agent any

    // Check the repository for new commits every 5 minutes (Poll SCM).
    triggers {
        pollSCM('H/5 * * * *')
    }

    environment {
        HEADLESS = '1'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/TimoteyPolyanskiy/saucedemo-autotests.git'
            }
        }

        stage('Static Code Analysis') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install pylint'
                // Dependencies are installed in the next stage, so import checks are skipped here.
                sh '.venv/bin/pylint --disable=import-error pages utils tests conftest.py'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Run UI Tests') {
            steps {
                script {
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        sh '.venv/bin/pytest --alluredir=reports/allure-results'
                    }
                }
            }
        }
    }

    post {
        always {
            allure includeProperties: false, jdk: '', results: [[path: 'reports/allure-results']]
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}
