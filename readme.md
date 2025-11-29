
docker run --rm -d --net rabbit-net --hostname rabbit-1 --name rabbit rabbitmq:3.8

#rmq uses hostname in identifier, need to know in K8s
<identifier>@<hostname>
Ports 
4369/tcp - port in cluster
5671/tcp -communication ports for app to produce/consume
5672/tcp -communication ports for app to produce/consume

#in container
rabbitmqctl status
#cli for plugins
rabbitmq-plugins list

to enable management dashboard, run docker with port mapping 8080:15672
rabbitmq-plugins enable rabbitmq_management

logins
guest/guest

#Python producer
docker build . -t rabbit-producer 
docker run --rm -it --net rabbit-net -p 80:80 rabbit-producer

#Python consumer
docker build . -t rabbit-consumer 
docker run --rm -it --net rabbit-net -p 81:81 rabbit-consumer