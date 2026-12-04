pipeline {
    agent any

    // Build trigger: poll GitHub every minute (use a webhook instead if Jenkins is publicly reachable)
    triggers {
        pollSCM('* * * * *')
    }

    environment {
        // CI enhancement #2: artifact versioned with build number + short git SHA
        VERSION = "${env.BUILD_NUMBER}-${env.GIT_COMMIT ? env.GIT_COMMIT.take(7) : 'local'}"
    }

    stages {
        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt'
            }
        }

        // CI enhancement #1: tests run BEFORE packaging; failing tests stop the pipeline
        stage('Test') {
            steps {
                sh '. .venv/bin/activate && pytest -v'
            }
        }

        stage('Package') {
            steps {
                sh "tar --exclude=.git --exclude=.venv --exclude=__pycache__ -czf sgpa-api-${VERSION}.tar.gz app.py test_app.py requirements.txt Dockerfile"
                archiveArtifacts artifacts: 'sgpa-api-*.tar.gz', fingerprint: true
            }
        }
    }

    post {
        success { echo "Build ${VERSION} succeeded." }
        failure { echo "Build ${VERSION} FAILED." }
    }
}
