from geometry_msgs.msg import Pose, Quaternion


class GraspEstimator:

    def __init__(self):
        pass

    def estimate(self, depth_image):
        """Calculate the grasp pose from the depth image (dummy implementation)"""
        calculated_pose = Pose()
        calculated_pose.position.x = 0.1
        calculated_pose.position.y = 0.2
        calculated_pose.position.z = 0.3
        calculated_pose.orientation = Quaternion(x=0.0, y=0.0, z=0.0, w=1.0)
        success = True
        return calculated_pose, success