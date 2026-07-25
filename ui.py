import cv2


class DashboardUI:

    def draw(self, frame, study_time, phone_detected):

        height, width = frame.shape[:2]

        # ==========================================
        # Header
        # ==========================================
        cv2.rectangle(frame, (0, 0), (width, 60), (45, 45, 45), -1)

        cv2.putText(
            frame,
            "SMART STUDY MONITOR",
            (25, 40),
            cv2.FONT_HERSHEY_DUPLEX,
            1,
            (255, 255, 255),
            2
        )

        # ==========================================
        # Bottom Dashboard
        # ==========================================
        cv2.rectangle(
            frame,
            (0, height - 170),
            (width, height),
            (35, 35, 35),
            -1
        )

        cv2.line(
            frame,
            (0, height - 170),
            (width, height - 170),
            (70, 70, 70),
            2
        )

        # ==========================================
        # Study Time
        # ==========================================
        cv2.putText(
            frame,
            "Study Time",
            (30, height - 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (200, 200, 200),
            2
        )

        cv2.putText(
            frame,
            study_time,
            (30, height - 70),
            cv2.FONT_HERSHEY_DUPLEX,
            1.2,
            (255, 255, 255),
            2
        )

        # ==========================================
        # Phone Status
        # ==========================================
        cv2.putText(
            frame,
            "Phone Status",
            (380, height - 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (200, 200, 200),
            2
        )

        if phone_detected:
            text = "PHONE DETECTED"
            color = (0, 0, 255)
        else:
            text = "NO PHONE"
            color = (0, 255, 0)

        cv2.putText(
            frame,
            text,
            (380, height - 70),
            cv2.FONT_HERSHEY_DUPLEX,
            1.1,
            color,
            2
        )

        # ==========================================
        # Footer
        # ==========================================
        cv2.putText(
            frame,
            "Press Q to Save & Exit",
            (30, height - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (180, 180, 180),
            2
        )

        return frame