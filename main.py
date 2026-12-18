


server={
    "ashis" : "621.845.5.3",
    "rahul" : "456.894.5.9",
    "krishna":"542.542.1.8",
    "alax": "987.146.2.6"
}


block_ip={"789.514.2.6","147.541.7.6","258.544.6.8"}


def block_ip_wall(sender_ip):
    if sender_ip in block_ip :
        return False
    return True


def search_dns(sender_ip , sent_to):
    if block_ip_wall(sender_ip) is True:
        if sent_to in server:
             print(f"your massege sent to {sent_to}")
        else:
             print(f"{sent_to} are note in server ")
    else:
         print("you are blocked")

