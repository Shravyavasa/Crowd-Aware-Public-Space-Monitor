import cv2

def count_people():
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()

    if ret:
        # Detect people
        (rects, weights) = hog.detectMultiScale(frame, winStride=(4, 4), padding=(8, 8), scale=1.05)

        # Save image for proof if people detected
        if len(rects) > 0:
            cv2.imwrite("detection_log.jpg", frame)

        cap.release()
        return len(rects)

    cap.release()
    return 0
