FROM ubuntu:20.04
LABEL MAINTAINER=DongJin<dongjin0114@gmail.com>

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y python3 python3-pip iperf3 && \
    pip3 install iperf3

COPY . /
