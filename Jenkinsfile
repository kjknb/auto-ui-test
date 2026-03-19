# Jenkinsfile
pipeline {
    agent any

    environment {
        PROJECT_NAME = "auto-ui-test"
        BASE_URL = "${env.BASE_URL ?: 'http://localhost:3000'}"
        FEISHU_WEBHOOK_URL = "${env.FEISHU_WEBHOOK_URL ?: ''}"
        PYTHONPATH = "${WORKSPACE}"
    }

    stages {
        stage('📦 Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/kjknb/auto-ui-test.git',
                    credentialsId: 'github-ssh-key'
            }
        }

        stage('🐍 Install') {
            steps {
                sh '''
                    set -eux
                    pip3 config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
                    pip3 install -r requirements.txt --break-system-packages
                    python3 -m playwright install chromium
                    python3 -m playwright install-deps chromium || true
                '''
            }
        }

        stage('🧪 Test') {
            steps {
                sh '''
                    export PYTHONPATH=${WORKSPACE}
                    pytest --cache-clear -s -v \
                        --base-url=${BASE_URL} \
                        --alluredir=reports/allure-results || true
                '''
            }
        }

        stage('📊 Report') {
            steps {
                sh 'allure generate reports/allure-results -o reports/allure-report --clean || true'
                allure([
                    includeProperties: false,
                    results: [[path: 'reports/allure-results']],
                    reportBuildPolicy: 'ALWAYS',
                ])
            }
        }
    }

    post {
        always {
            sh 'rm -rf __pycache__ .pytest_cache'
            archiveArtifacts artifacts: 'screenshots/**', allowEmptyArchive: true
        }
        success {
            sh '''
                python3 common/notify_feishu.py \
                    "✅ ${PROJECT_NAME} UI测试通过 🎉\\n报告: ${BUILD_URL}Allure_Report/" || true
            '''
        }
        failure {
            sh '''
                python3 common/notify_feishu.py \
                    "❌ ${PROJECT_NAME} UI测试失败！\\n报告: ${BUILD_URL}Allure_Report/" || true
            '''
        }
    }
}
