pipeline {
  agent any

  parameters {
    string(name: 'NAME', defaultValue: 'Ankit', description: 'Name to greet')
    string(name: 'REPEAT', defaultValue: '3', description: 'How many times to print greeting')
    string(name: 'SLEEP', defaultValue: '0.5', description: 'Sleep seconds between prints')
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Run Python') {
      steps {
        // Use forward slashes or %WORKSPACE% in Windows batch
        bat 'python "%WORKSPACE%\\test.py" --name "%NAME%" --repeat %REPEAT% --sleep %SLEEP%'
      }
    }
  }
}
