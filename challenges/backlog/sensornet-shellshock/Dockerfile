FROM ubuntu:20.04
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y apache2 build-essential wget

# Compile Bash 4.3 vulnérable (pré-patch Shellshock)
WORKDIR /usr/src
RUN wget https://ftp.gnu.org/gnu/bash/bash-4.3.tar.gz && \
    tar xzf bash-4.3.tar.gz && \
    cd bash-4.3 && \
    ./configure --prefix=/usr/local/vulnbash && \
    make && make install

RUN a2enmod cgi

COPY sensor_status.cgi /usr/lib/cgi-bin/sensor_status.cgi
RUN sed -i 's/\r$//' /usr/lib/cgi-bin/sensor_status.cgi && \
    chmod +x /usr/lib/cgi-bin/sensor_status.cgi

RUN mkdir -p /opt/sensornet
COPY flag.txt /opt/sensornet/flag.txt
RUN chmod 644 /opt/sensornet/flag.txt

EXPOSE 80
CMD ["apachectl", "-D", "FOREGROUND"]