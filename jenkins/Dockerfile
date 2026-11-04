FROM jenkins/jenkins:lts
USER root
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv \
    chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*
RUN curl -o allure.tgz -Ls https://github.com/allure-framework/allure2/releases/download/2.46.1/allure-2.46.1.tgz \
    && tar -zxvf allure.tgz -C /opt/ \
    && rm allure.tgz \
    && ln -s /opt/allure-2.46.1/bin/allure /usr/local/bin/allure
USER jenkins
# Plugins needed by the pipeline: Pipeline, Git, Stage View, Allure, Configuration as Code.
RUN jenkins-plugin-cli --plugins workflow-aggregator git pipeline-stage-view allure-jenkins-plugin configuration-as-code
# Allure tool registration (Configuration as Code) and no setup wizard for this local lab instance.
COPY casc.yaml /usr/share/jenkins/casc.yaml
ENV CASC_JENKINS_CONFIG=/usr/share/jenkins/casc.yaml
ENV JAVA_OPTS=-Djenkins.install.runSetupWizard=false
