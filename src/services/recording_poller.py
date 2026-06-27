import time

class RecordingPoller:

    def __init__(self, client):
        self.client = client

    def poll(self, recording_id):

        delay = 5

        for attempt in range(6):

            recording = self.client.fetch(recording_id)

            if recording:
                return recording

            time.sleep(delay)

            delay *= 2

        raise Exception("Recording not available")