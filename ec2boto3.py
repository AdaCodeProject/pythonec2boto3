
import boto3

ec2_resource = boto3.resource('ec2')

sg = ec2_resource.SecurityGroup("sg-00faed480259e2389")


ec2_resource.create_instances(
    ImageId = "ami-0c398cb65a93047f2",
    MinCount = 1,
    MaxCount = 1,
    InstanceType = "t3.micro",
    KeyName = "ec2botokey",
    BlockDeviceMappings = [
        {
            'DeviceName': '/dev/sda1',
            'Ebs': {
                'VolumeSize': 20,
                'VolumeType': 'gp2',
                'DeleteOnTermination': False
            }
        }
    ],
    TagSpecifications = [
        { 
        
        'ResourceType': 'instance', 
        'Tags' : [
             {  
            'Key': 'Name',
            'Value': 'FinalEC2serverX'
             }
                , 
            {
                'Key': 'Env',
                'Value': 'Preprod'
            }
        ] 
        } 
       ],
    UserData = """#!/bin/bash
                  #update the package list
                  sudo apt update -y
                  #Install apache
                  sudo apt install apache2 -y
                  #Start apache service
                  sudo systemctl start apache2
                  #Enable apache service
                  sudo systemctl enable apache2 
                  echo "<html><body><hi>WELCOME TO APACHE -DAVE</h1></body></html>" | sudo tee /var/www/html/index.html
                  #Allow service from firewall
                  sudo ufw allow 80/tcp
                  sudo ufw allow 'Apache'
                  sudo ufw reload        """,
                 
 )


# sg.authorize_ingress(
    
#     IpPermissions=[
#         {
#             "IpProtocol": "tcp",
#             "FromPort": 80,
#             "ToPort": 80,
#             "IpRanges":[
#                 {"CidrIp": "0.0.0.0/0"}
#             ],
#         }
#     ]
# )

print("My instance has been created")
