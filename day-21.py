class Messenger:
    def send_message(self):
        print('text message sent')
    def receive__message(self):
        print('text message received') 
class internalMessenger(Messenger):
    pass
class Whatsapp(Messenger):
    def send_message(self):
        print('text,photos,videos&files is sent')
    def receive_message(self):
        print('text,photos,videos&files is recieved')
    def set_dp(self):
        print(' dp is set')
    def set_status(self):
        print(' status is set')
im =internalMessenger()
im.send_message()
im.receive__message()   

wp = Whatsapp()



