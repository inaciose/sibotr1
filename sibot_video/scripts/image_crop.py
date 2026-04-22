#!/usr/bin/env python3

# Imports
import sys
import cv2
import rospy
from sensor_msgs.msg._Image import Image
from cv_bridge.core import CvBridge

# Callback function to receive image
def message_RGB_ReceivedCallback(message):
    global img_rbg
    global have_img
    global bridge
    img_rbg = bridge.imgmsg_to_cv2(message, "bgr8")
    have_img = True

    # crop image
    img_rbg = img_rbg[image_r1:image_r2, image_c1:image_c2]

    # Change the cv2 image to imgmsg and publish
    msg_frame = bridge.cv2_to_imgmsg(img_rbg, "bgr8") 
    imagePub.publish(msg_frame)

def main():
    # Global variables
    global bridge
    global img_rbg
    global have_img
    global imagePub
    global image_r1
    global image_r2
    global image_c1
    global image_c2

    # Init Node
    rospy.init_node('image_crop', anonymous=False)

    image_raw_topic = rospy.get_param('~image_raw_topic', '/usb_cam/image_raw')
    image_crop_topic = rospy.get_param('~image_raw_topic', '/usb_cam/image_crop') 
    image_view = rospy.get_param('~image_view', 1)
    image_r1 = rospy.get_param('image_r1', 80)
    image_r2 = rospy.get_param('image_r2', 240)
    image_c1 = rospy.get_param('image_c1', 0)
    image_c2 = rospy.get_param('image_c2', 320)    
    rate_hz = rospy.get_param('~rate', 30)

    # Subscribe and pubblish topics
    rospy.Subscriber(image_raw_topic, Image, message_RGB_ReceivedCallback)
    imagePub = rospy.Publisher(image_crop_topic, Image, queue_size=2)

    # Create an object of the CvBridge class
    bridge = CvBridge()

    # set loop rate 
    rate = rospy.Rate(rate_hz)

    # only to display saved image counter
    counter = 0

    have_img = False

    while  True:
        if not have_img:
            rate.sleep()
            continue 
        
        if image_view:
            # Display the resulting frame
            cv2.imshow('frame', img_rbg)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        counter += 1     
        rate.sleep()

    rospy.loginfo('Done. exit now!')
    sys.exit(0)    

if __name__ == '__main__':
    main()

