import cv2

class Processing:
    def __init__(self):
        self.sift = cv2.SIFT_create() 

    def processFrame(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        keypoints = self.sift.detect(gray, None)

        cv2.drawKeypoints(frame, keypoints, frame, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
        return frame
