class Gradebookerror(Exception):
    """ Gradebook exception"""


class Recordformaterror(Gradebookerror):
    """rasised when a raw line cannot be parsed"""


class ScorerangeError(Gradebookerror):
    """raised when a score is out of range """

    def __init__(self,message,payload):
        super().__init__(message)
        self.payload = payload


