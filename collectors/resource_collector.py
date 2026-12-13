
import boto3


def get_ec2_instances():

    ec2 = boto3.client("ec2")

    response = ec2.describe_instances()

    instances = []

    for reservation in response["Reservations"]:

        for instance in reservation["Instances"]:

            instances.append({
                "instance_id": instance["InstanceId"],
                "instance_type": instance["InstanceType"],
                "state": instance["State"]["Name"]
            })

    return instances


def get_ebs_volumes():

    ec2 = boto3.client("ec2")

    response = ec2.describe_volumes()

    volumes = []

    for volume in response["Volumes"]:

        volumes.append({
            "volume_id": volume["VolumeId"],
            "size_gb": volume["Size"],
            "state": volume["State"]
        })

    return volumes


if __name__ == "__main__":

    print("EC2 INSTANCES")

    for instance in get_ec2_instances():
        print(instance)

    print("\nEBS VOLUMES")

    for volume in get_ebs_volumes():
        print(volume)
