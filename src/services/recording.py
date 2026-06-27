from services.recording_poller import RecordingPoller


class RecordingService:

    def __init__(self, client):
        self.client = client
        self.poller = RecordingPoller(client)

    def fetch(self, recording_id):

        recording = self.poller.poll(recording_id)

        return {
            "recording_id": recording_id,
            "status": "UPLOADED",
            "location": "/recordings/" + recording_id + ".mp3",
        }